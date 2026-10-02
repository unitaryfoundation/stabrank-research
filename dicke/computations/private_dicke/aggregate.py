"""Certificate-side check of the deep-stage batch outputs.

    aggregate.py D72|W7 [--partition P] [--results-dir D] [--dry-run] [--partial]
                 [--no-reenumerate] [--recheck K] [--recheck-seed S] [--recheck-dir D]

Checks, in order: the partition's own hash; that the census files it names
are present with the recorded hashes, tile the pivot orbits exactly once
and merge to the partition's cover list; that the degenerate list has the
hash the partition names and (unless --no-reenumerate) equals a fresh run
of degenerate_lists.py; that the batch item ids tile the item list exactly
once; every batch file present; each file's two hashes; geometry,
partition hash, degenerate hash and target equal to the partition's; every
`undecided` list empty and every `refused` count zero; every hit
re-decided here from its phase codes; and, unless --dry-run, K batches
re-run from scratch (indices from numpy's default_rng(S) over the batches
present) and compared on their decision content: a content hash computed
here over the batch geometry, the counts, the undecided list, and every
hit's terms and decisions (content_record; NOTES.md 8.10), plus a
field-by-field comparison of those fields with the differences printed;
the stored deterministic_sha256, which also covers the matcher settings,
the matcher path per item, and fields added to the record since the first
pass, is reported as informational only. For D72 it additionally
requires that no hit is a rank-4 decomposition and then prints
`AGGREGATE PASSED D72`; for W7 hits are expected and it writes the list of
distinct rank-4 decompositions found (results/W7/deep_decompositions.json)
for certificate.py. Exit 0 when passed, 2 when a D72 batch reports a
decomposition, 1 otherwise.
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deep_common as cm  # noqa: E402

DET, FULL = "deterministic_sha256", "sha256"

# The decision content of a batch record (NOTES.md 8.10): what certifies the
# mathematics, and nothing about how or how fast it was computed. A hit is
# reduced to its base, its terms as phase codes, and the exact and numeric
# decisions on them; free_parameters is left out (it records which matcher
# path produced the hit, not what the hit is).
HIT_DECISION_KEYS = ("stage", "cover", "hidden", "terms", "exact_mod_p2", "numeric", "agree", "decomposition",
                     "span", "rank", "terms_count", "independent", "nonzero")
UNDECIDED_KEYS = ("stage", "cover", "hidden", "reason")
CONTENT_KEYS = ("batch", "which", "target", "n1", "rank", "N", "partition_sha256", "degenerate_sha256",
                "covers", "matched", "refused", "hit_count", "decompositions")
CONTENT_FIELDS_DOC = ("batch geometry (index, stage, item ids); which, target, n1, rank, N; the partition and "
                      "degenerate-list hashes; covers, matched, refused, hit_count, decompositions; the undecided "
                      "list (stage, cover, hidden, reason); every hit's stage, cover, hidden, terms, exact_mod_p2, "
                      "numeric, agree, decomposition, span, rank, terms_count, independent, nonzero. Not compared: "
                      "matcher, bc_matcher, first_cap_s, second_cap_s, matcher_used, fallbacks, solution_hist, "
                      "overrides, free_parameters, timings, host, versions, and the legacy deterministic_sha256.")


def content_record(rec):
    """The decision content of a batch record, as a canonical dict."""
    out = {k: rec.get(k) for k in CONTENT_KEYS}
    out["undecided"] = [{k: u.get(k) for k in UNDECIDED_KEYS} for u in rec.get("undecided", [])]
    hits = [{k: h.get(k) for k in HIT_DECISION_KEYS} for h in rec.get("hits", [])]
    # hits are a set: the order in which a matcher path finds them is not content
    out["hits"] = sorted(hits, key=cm.canonical_json)
    return out


def content_sha256(rec):
    return cm.sha256_json(content_record(rec))


def compare_decisions(old, new):
    """Field-by-field differences of the decision content of two records of
    the same batch: a list of strings, empty when they agree."""
    a, b = content_record(old), content_record(new)
    diffs = []
    for k in CONTENT_KEYS:
        if a[k] != b[k]:
            diffs.append(f"{k}: stored {a[k]!r}, re-run {b[k]!r}")
    if a["undecided"] != b["undecided"]:
        diffs.append(f"undecided: stored {len(a['undecided'])} item(s) {a['undecided'][:2]}, "
                     f"re-run {len(b['undecided'])} {b['undecided'][:2]}")
    if a["hits"] != b["hits"]:
        sa = {cm.canonical_json(h) for h in a["hits"]}
        sb = {cm.canonical_json(h) for h in b["hits"]}
        diffs.append(f"hits: {len(sa - sb)} stored hit(s) missing from the re-run, {len(sb - sa)} new in the re-run "
                     f"(stored {len(a['hits'])}, re-run {len(b['hits'])})")
    return diffs


def split_record(rec):
    det, full, before = {}, {}, True
    for k, v in rec.items():
        if k == FULL:
            break
        full[k] = v
        if k == DET:
            before = False
        elif before:
            det[k] = v
    return det, full


def check_batch(rec, part, geo, problems):
    idx = geo["index"]
    det, full = split_record(rec)
    if cm.sha256_json(det) != rec.get(DET):
        problems.append(f"batch {idx}: deterministic hash does not match its content")
    if cm.sha256_json(full) != rec.get(FULL):
        problems.append(f"batch {idx}: record hash does not match its content")
    b = rec.get("batch", {})
    if b.get("index") != idx or b.get("stage") != geo["stage"] or b.get("item_ids") != geo["item_ids"]:
        problems.append(f"batch {idx}: geometry differs from the partition's")
    if rec.get("partition_sha256") != part["sha256"]:
        problems.append(f"batch {idx}: ran against a different partition")
    if rec.get("degenerate_sha256") != part["degenerate_sha256"]:
        problems.append(f"batch {idx}: ran against a different degenerate list")
    for key, want in (("which", part["which"]), ("n1", cm.N1), ("rank", cm.RANK), ("N", part["N"])):
        if rec.get(key) != want:
            problems.append(f"batch {idx}: {key} = {rec.get(key)}, expected {want}")
    if rec.get("covers") != len(geo["item_ids"]):
        problems.append(f"batch {idx}: {rec.get('covers')} covers, partition lists {len(geo['item_ids'])}")
    if rec.get("matched", 0) + rec.get("refused", 0) + sum(1 for u in rec.get("undecided", []) if "hit" not in u) \
            != rec.get("covers", 0):
        problems.append(f"batch {idx}: matched + refused + undecided runs do not equal covers")
    if sum(rec.get("solution_hist", {}).values()) != rec.get("matched", 0):
        problems.append(f"batch {idx}: the solution histogram does not sum to matched")
    if rec.get("undecided"):
        problems.append(f"batch {idx}: {len(rec['undecided'])} undecided item(s)")
    if rec.get("refused"):
        problems.append(f"batch {idx}: {rec['refused']} refused item(s)")
    if rec.get("hit_count") != len(rec.get("hits", [])):
        problems.append(f"batch {idx}: hit_count disagrees with the hits list")
    if rec.get("decompositions") != sum(h.get("decomposition", False) for h in rec.get("hits", [])):
        problems.append(f"batch {idx}: decompositions disagrees with the hits' decisions")


def redecide_hits(records, geom, problems):
    found = []
    for idx, rec in sorted(records.items()):
        for h_i, h in enumerate(rec.get("hits", [])):
            d = cm.decide_terms(h["terms"], geom)
            for key in ("exact_mod_p2", "numeric", "decomposition", "span", "rank", "terms_count"):
                if d[key] != h.get(key):
                    problems.append(f"batch {idx} hit {h_i}: stored {key} = {h.get(key)}, re-decided {d[key]}")
            if not d["agree"]:
                problems.append(f"batch {idx} hit {h_i}: modular and numeric decisions disagree")
            if d["decomposition"]:
                found.append((idx, {**h, "residual": d["residual"]}))
    return found


def check_lists(which, part, reenumerate, problems):
    try:
        covers4, cen = cm.merge_census(which, 4, require_complete=True)
    except (OSError, ValueError) as exc:
        problems.append(f"census: {exc}")
        covers4, cen = [], None
    if cen is not None:
        if cen["files"] != part["census4"]["files"]:
            problems.append("census files or their hashes differ from the partition's")
        if len(covers4) != part["census4_covers"] or not part["census4_complete"]:
            problems.append(f"census merges to {len(covers4)} covers, partition says {part['census4_covers']} "
                            f"(complete: {part['census4_complete']})")
    try:
        deg = cm.load_degenerate(which, part["degenerate_sha256"])
    except (OSError, ValueError) as exc:
        problems.append(str(exc))
        return
    items = [[st, list(c), h] for st, c, h in cm.stage_items(which, covers4, deg)]
    if items != part["items"]:
        problems.append("the partition's item list differs from the census and degenerate list")
    ids = sorted(k for geo in part["batch_geometry"] for k in geo["item_ids"])
    if ids != list(range(len(part["items"]))):
        problems.append("the batch item ids do not tile the item list exactly once")
    for geo in part["batch_geometry"]:
        if any(part["items"][k][0] != geo["stage"] for k in geo["item_ids"]):
            problems.append(f"batch {geo['index']}: an item is not of stage {geo['stage']}")
    if reenumerate:
        t0 = time.time()
        proc = subprocess.run([sys.executable, os.path.join(cm.HERE, "degenerate_lists.py"), which],
                              cwd=cm.ROOT, capture_output=True, text=True)
        line = [ln for ln in proc.stdout.splitlines() if "sha256" in ln]
        fresh = line[0].split("sha256 ")[-1].strip() if line else None
        if fresh is None or not deg["sha256"].startswith(fresh):
            problems.append(f"fresh degenerate enumeration hash {fresh} differs from the stored {deg['sha256'][:16]}")
        print(f"degenerate lists re-enumerated in {time.time() - t0:.0f}s: "
              f"{'equal to' if fresh and deg['sha256'].startswith(fresh) else 'DIFFERENT from'} the stored list")


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("which", choices=list(cm.TARGETS))
    ap.add_argument("--partition", default=None)
    ap.add_argument("--results-dir", default=None)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--partial", action="store_true")
    ap.add_argument("--no-reenumerate", action="store_true")
    ap.add_argument("--recheck", type=int, default=2)
    ap.add_argument("--recheck-seed", type=int, default=20260923)
    ap.add_argument("--recheck-dir", default=None)
    a = ap.parse_args(argv[1:])
    cm.lower_priority()
    which = a.which
    part_path = a.partition or os.path.join(cm.DATA, f"partition_{which}.json")
    results_dir = a.results_dir or os.path.join(cm.RESULTS, which)
    problems = []
    try:
        part = cm.load_hashed(part_path, "partition")
    except (OSError, ValueError) as exc:
        print(f"NOT PASSED: {exc}")
        return 1
    geom = cm.geometry(which)
    print(f"partition {os.path.relpath(part_path, cm.ROOT)}: {part['target']}, {part['batches']} batches, "
          f"{len(part['items'])} items {part['items_by_stage']}, sha256 {part['sha256'][:16]}")
    check_lists(which, part, not a.no_reenumerate, problems)
    records, missing = {}, []
    for geo in part["batch_geometry"]:
        path = os.path.join(results_dir, f"batch_{geo['index']}.json")
        if not os.path.exists(path):
            missing.append(geo["index"])
            continue
        records[geo["index"]] = json.load(open(path))
        check_batch(records[geo["index"]], part, geo, problems)
    found = redecide_hits(records, geom, problems)
    tot = {}
    for r in records.values():
        s = r["batch"]["stage"]
        t = tot.setdefault(s, {"batches": 0, "covers": 0, "hits": 0, "cpu_s": 0.0})
        t["batches"] += 1
        t["covers"] += r["covers"]
        t["hits"] += r["hit_count"]
        t["cpu_s"] += r.get("cpu_s", 0.0)
    print(f"batches present {len(records)}/{part['batches']}" + (f", missing {len(missing)}" if missing else ""))
    for s, t in sorted(tot.items()):
        n = part["items_by_stage"][s]
        print(f"stage {s}: {t['batches']} batches, {t['covers']}/{n} items, {t['hits']} hits, {t['cpu_s'] / 3600:.2f} CPU-h "
              f"({t['cpu_s'] / max(1, t['covers']):.2f}s per item, projected {t['cpu_s'] / max(1, t['covers']) * n / 3600:.1f} CPU-h)")
    for p in problems[:50]:
        print(f"PROBLEM: {p}")
    if which == "D72" and found:
        idx, h = found[0]
        print(f"DECOMPOSITION FOUND: D(7,2) lies in the span of {h['terms_count']} stabilizer states (batch {idx}, base "
              f"{h['cover']} + {h['hidden']} hidden, residual {h['residual']:.2e}); chi(D(7,2)) <= 4; {len(found)} such hit(s)")
        return 2
    if missing and not a.partial:
        print(f"NOT PASSED: {len(missing)} batch(es) missing, first {missing[:10]}")
        return 1
    if problems:
        print(f"NOT PASSED: {len(problems)} problem(s)")
        return 1
    if which == "W7":
        seen = {}
        for idx, h in found:
            seen.setdefault(tuple(sorted(bytes(c) for c in h["terms"])), h)
        os.makedirs(results_dir, exist_ok=True)
        with open(os.path.join(results_dir, "deep_decompositions.json"), "w") as f:
            json.dump({"partition_sha256": part["sha256"], "complete": not missing,
                       "decompositions": [h["terms"] for h in seen.values()]}, f)
        print(f"W_7: {len(seen)} distinct rank-4 decompositions from the deep stage written for the lift")
    if a.dry_run:
        print("dry run: re-runs skipped; NOT PASSED")
        return 1 if missing else 0
    pool = sorted(records)
    n = min(a.recheck, len(pool))
    rng = np.random.default_rng(a.recheck_seed)
    picks = sorted(int(pool[x]) for x in rng.choice(len(pool), size=n, replace=False)) if n else []
    out_dir = a.recheck_dir or tempfile.mkdtemp(prefix=f"dicke_{which}_recheck_")
    print(f"seed: {a.recheck_seed}")
    print(f"re-running {n} batch(es): {picks} -> {out_dir}")
    bad = []
    for idx in picks:
        cmd = ["nice", "-n", "19", sys.executable, os.path.join(cm.HERE, "batch.py"), which, str(idx),
               "--partition", part_path, "--out-dir", out_dir, "--force"]
        t0 = time.time()
        proc = subprocess.run(cmd, cwd=cm.ROOT, capture_output=True, text=True)
        path = os.path.join(out_dir, f"batch_{idx}.json")
        if proc.returncode not in (0, 2) or not os.path.exists(path):
            bad.append(idx)
            print(f"  batch {idx}: re-run failed (exit {proc.returncode})")
            continue
        new = json.load(open(path))
        diffs = compare_decisions(records[idx], new)
        h_old, h_new = content_sha256(records[idx]), content_sha256(new)
        same = not diffs and h_old == h_new
        legacy = new.get(DET) == records[idx].get(DET)
        print(f"  batch {idx}: {time.time() - t0:.0f}s, content hash stored {h_old[:16]} re-run {h_new[:16]} "
              f"{'MATCH' if same else 'DIFFER'}; decision fields {'equal' if not diffs else 'DIFFER'}"
              f" (legacy deterministic hash {'equal' if legacy else 'differs'}, informational)")
        for d in diffs:
            print(f"    {d}")
        if not same:
            bad.append(idx)
    print(f"recheck compares: {CONTENT_FIELDS_DOC}")
    if bad:
        print(f"NOT PASSED: re-run mismatch on batch(es) {bad}")
        return 1
    if missing:
        print(f"partial: re-runs match; NOT PASSED ({len(missing)} batches missing)")
        return 1
    digest = cm.sha256_json({str(k): content_sha256(r) for k, r in sorted(records.items())})
    print(f"content hashes: {len(records)} batches, digest over all {digest[:16]}; rechecked "
          + ", ".join(f"{idx} {content_sha256(records[idx])[:16]}" for idx in picks))
    print(f"AGGREGATE PASSED {which}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
