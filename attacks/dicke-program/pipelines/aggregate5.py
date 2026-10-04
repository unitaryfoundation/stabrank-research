"""Certificate-side check of the rank-5 batch records (deep5.py, batch5.py).

    aggregate5.py D72 [--partition P] [--results-dir D] [--dry-run] [--partial]
                  [--no-reenumerate] [--recheck K] [--recheck-seed S] [--recheck-dir D]

Checks, in order: the partition's own hash and completeness; the census
summary it names (content hash, completeness, min_depth 2) and that the
unit files present carry the recorded content hashes; the lists5 file it
names (hash) and, unless --no-reenumerate, a fresh enumeration of the
small lists (the flat orbit tables, the repeated multisets of the
3-covers and 2-covers, the H3/H2 bases from the stored census and
degenerate files) equal to the stored ones; that the batch item ids tile
the item list exactly once and the stage A ranges tile every census unit;
every batch file present with both hashes matching its content, geometry
and input hashes equal to the partition's, every undecided list empty and
refused count zero, every item's configuration count equal to the number
of flat orbits of its stage and mode, every hit re-decided here from its
phase codes; and, unless --dry-run, K batches re-run from scratch
(numpy's default_rng(S) over the batches present) and compared on their
decision content (content_record below). Requires that no hit is a rank-5
decomposition and prints AGGREGATE PASSED D72 rank 5. Exit 0 when passed,
2 when a batch reports a decomposition, 1 otherwise.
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
import deep5 as d5  # noqa: E402

DET, FULL = "deterministic_sha256", "sha256"
HIT_DECISION_KEYS = ("stage", "cover", "hidden", "terms", "exact_mod_p2", "numeric", "agree", "decomposition",
                     "span", "rank", "terms_count", "independent", "nonzero")
UNDECIDED_KEYS = ("stage", "cover", "hidden", "reason")
ITEM_KEYS = ("stage", "cover", "hidden", "mode", "configs")
CONTENT_KEYS = ("batch", "which", "target", "n1", "rank", "N", "partition_sha256", "census5_content_sha256",
                "lists5_sha256", "covers", "matched", "refused", "hit_count", "decompositions", "units")
CONTENT_FIELDS_DOC = ("batch geometry (index, stage, item ids); which, target, n1, rank, N; the partition, census, "
                      "and list hashes; covers, matched, refused, hit_count, decompositions; the census units and "
                      "ranges of a stage A batch; per item its stage, cover, hidden count, mode, and the number of "
                      "flat configurations decided; the undecided list (stage, cover, hidden, reason); every hit's "
                      "stage, cover, hidden, terms, exact_mod_p2, numeric, agree, decomposition, span, rank, "
                      "terms_count, independent, nonzero. Not compared: matcher settings and paths, caps, fallbacks, "
                      "per-run statistics, solution histograms, timings, host, versions, overrides, and the legacy "
                      "deterministic_sha256.")


def content_record(rec):
    out = {k: rec.get(k) for k in CONTENT_KEYS}
    out["items"] = [{k: it.get(k) for k in ITEM_KEYS} for it in rec.get("items", [])]
    out["undecided"] = [{k: u.get(k) for k in UNDECIDED_KEYS} for u in rec.get("undecided", [])]
    hits = [{k: h.get(k) for k in HIT_DECISION_KEYS} for h in rec.get("hits", [])]
    out["hits"] = sorted(hits, key=cm.canonical_json)
    return out


def content_sha256(rec):
    return cm.sha256_json(content_record(rec))


def compare_decisions(old, new):
    a, b = content_record(old), content_record(new)
    diffs = []
    for k in CONTENT_KEYS + ("items",):
        if a[k] != b[k]:
            diffs.append(f"{k}: stored {str(a[k])[:200]!r}, re-run {str(b[k])[:200]!r}")
    if a["undecided"] != b["undecided"]:
        diffs.append(f"undecided: stored {len(a['undecided'])} {a['undecided'][:2]}, re-run {len(b['undecided'])} {b['undecided'][:2]}")
    if a["hits"] != b["hits"]:
        sa = {cm.canonical_json(h) for h in a["hits"]}
        sb = {cm.canonical_json(h) for h in b["hits"]}
        diffs.append(f"hits: {len(sa - sb)} stored hit(s) missing from the re-run, {len(sb - sa)} new")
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
    for key in ("partition_sha256", "census5_content_sha256", "lists5_sha256"):
        if rec.get(key) != part[key if key != "partition_sha256" else "sha256"]:
            problems.append(f"batch {idx}: {key} differs from the partition's")
    for key, want in (("which", part["which"]), ("n1", cm.N1), ("rank", d5.RANK), ("N", part["N"])):
        if rec.get(key) != want:
            problems.append(f"batch {idx}: {key} = {rec.get(key)}, expected {want}")
    # covers: stage A counts covers of the unit ranges, the others one per item
    if geo["stage"] == "A":
        want = sum(part["items"][k][1][2] - part["items"][k][1][1] for k in geo["item_ids"])
        units = rec.get("units", [])
        if [[u["unit"], u["range"]] for u in units] != [[part["items"][k][1][0], part["items"][k][1][1:]] for k in geo["item_ids"]]:
            problems.append(f"batch {idx}: census unit ranges differ from the partition's")
        for u in units:
            pu = part["census5_units"][u["unit"]]
            if u["file"] != pu["file"] or u["content_sha256"] != pu["content_sha256"]:
                problems.append(f"batch {idx}: unit {u['unit']} file or hash differs from the census summary")
        if sum(rec.get("solution_hist", {}).values()) != rec.get("covers", 0):
            problems.append(f"batch {idx}: the solution histogram does not sum to covers")
    else:
        want = len(geo["item_ids"])
        if len(rec.get("items", [])) != want:
            problems.append(f"batch {idx}: {len(rec.get('items', []))} item records, partition lists {want}")
        for it, k in zip(rec.get("items", []), geo["item_ids"]):
            st, cover, hidden, mode = part["items"][k]
            if it["stage"] != st or it["cover"] != list(cover) or it["hidden"] != hidden or it["mode"] != mode:
                problems.append(f"batch {idx}: item record differs from partition item {k}")
            n_cfg = len(d5.configs_for(st, mode, part["flats"]))
            if it["configs"] != n_cfg:
                problems.append(f"batch {idx}: item {k} decided {it['configs']} configurations of {n_cfg}")
    if rec.get("covers") != want:
        problems.append(f"batch {idx}: {rec.get('covers')} covers, partition lists {want}")
    if rec.get("matched", 0) + rec.get("refused", 0) + sum(1 for u in rec.get("undecided", []) if "hit" not in u) \
            != rec.get("covers", 0):
        problems.append(f"batch {idx}: matched + refused + undecided runs do not equal covers")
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


def check_inputs(which, part, reenumerate, problems):
    try:
        census5 = d5.load_census5(which, part["census5_content_sha256"])
    except (OSError, ValueError) as exc:
        problems.append(f"census summary: {exc}")
        census5 = None
    if census5 is not None:
        if census5["units"] != part["census5_units"]:
            problems.append("the census units differ from the partition's")
        # unit files present with their hashes (the covers themselves are re-read by the batches)
        import census5 as c5
        missing = 0
        for u in census5["units"]:
            path = os.path.join(d5.DATA, u["file"])
            if not os.path.exists(path):
                missing += 1
                continue
            rec = json.load(open(path))
            if c5.sha256_json({k: rec[k] for k in c5.CONTENT_KEYS}) != u["content_sha256"]:
                problems.append(f"census unit {u['file']}: content hash differs from the summary")
        if missing:
            problems.append(f"{missing} census unit file(s) absent")
        # the stage A ranges tile every unit exactly once
        ranges = {}
        for st, c, h, m in part["items"]:
            if st == "A":
                ranges.setdefault(c[0], []).append((c[1], c[2]))
        for u, unit in enumerate(census5["units"]):
            rs = sorted(ranges.get(u, []))
            pos = 0
            for lo, hi in rs:
                if lo != pos:
                    problems.append(f"census unit {u}: stage A ranges do not tile it")
                    break
                pos = hi
            if pos != unit["survivors"]:
                problems.append(f"census unit {u}: stage A ranges cover {pos} of {unit['survivors']} covers")
    try:
        lists = d5.load_lists5(which, part["lists5_sha256"], name=part.get("lists5_file"))
    except (OSError, ValueError) as exc:
        problems.append(str(exc))
        return
    if census5 is not None:
        items = [[st, list(c), h, m] for st, c, h, m in d5.stage_items5(lists, census5, part["a_chunk"])]
        if items != part["items"]:
            problems.append("the partition's item list differs from the census summary and lists")
    ids = sorted(k for geo in part["batch_geometry"] for k in geo["item_ids"])
    if ids != list(range(len(part["items"]))):
        problems.append("the batch item ids do not tile the item list exactly once")
    for geo in part["batch_geometry"]:
        if any(part["items"][k][0] != geo["stage"] for k in geo["item_ids"]):
            problems.append(f"batch {geo['index']}: an item is not of stage {geo['stage']}")
    if reenumerate:
        t0 = time.time()
        from lists5 import flat_tables
        if flat_tables() != lists["flats"]:
            problems.append("the flat orbit tables differ from a fresh enumeration")
        proc = subprocess.run([sys.executable, os.path.join(cm.HERE, "lists5.py"), which, "check"],
                              cwd=cm.ROOT, capture_output=True, text=True)
        ok = proc.returncode == 0 and "LISTS CHECK PASSED" in proc.stdout
        if not ok:
            problems.append(f"lists5 check failed: {proc.stdout[-500:]} {proc.stderr[-300:]}")
        print(f"lists re-checked in {time.time() - t0:.0f}s: {'equal' if ok else 'DIFFERENT'}")
        if lists.get("orbit_reduction"):
            check_orbit_reduction(which, lists, problems)


def check_orbit_reduction(which, lists, problems, sample=20000, seed=20261004):
    """The orbit-reduced lists (lists5_orbits.py): the group's generators are
    re-derived by symmetry5.py and must hash as recorded; every stored
    class-B and class-C representative must be fixed by the canonical form
    under the group closed from those generators (so the stored lists are
    sets of canonical representatives); and random samples of the original
    route parts (data/lists5_parts) and of the stored original list's
    counts must canonicalize into the stored representative sets, with the
    original list's sha256 as recorded. Completeness over the whole original
    list is the content of the orbits5 run records
    (results/D72_rank5/orbits/), whose representative hashes are compared."""
    import glob
    import hashlib
    import numpy as np
    import symmetry5
    import orbits5
    t0 = time.time()
    red = lists["orbit_reduction"]
    group = red["group"]
    found = symmetry5.enumerate_group(verbose=False)
    if 2 * len(found) != red["group_order"]:
        problems.append(f"orbit reduction: symmetry5 finds {len(found)} maps, the lists record order {red['group_order']}")
    sym = np.load(os.path.join(d5.DATA, f"symmetry5_{which}.npz"))
    gens = sym["G_generators"] if group == "G" else sym["Gp_generators"]
    if hashlib.sha256(np.ascontiguousarray(gens, dtype=np.int32).tobytes()).hexdigest() != red["generators_sha256"]:
        problems.append("orbit reduction: the stored generators differ from the recorded hash")
    G = orbits5.load_group(group)
    if len(G) != red["group_order"]:
        problems.append(f"orbit reduction: closure order {len(G)} differs from the recorded {red['group_order']}")
    orbits5._init(G)
    repsB = np.array(lists["B"]["covers"], dtype=np.int32)
    repsC = np.array(lists["C"]["covers"], dtype=np.int32)
    reps = np.concatenate([repsB, repsC])
    if hashlib.sha256(np.ascontiguousarray(np.array(sorted(map(tuple, reps.tolist()))), dtype=np.int32).tobytes()).hexdigest() \
            != red["representatives_sha256"] and hashlib.sha256(np.ascontiguousarray(reps, dtype=np.int32).tobytes()).hexdigest() \
            != red["representatives_sha256"]:
        # the npz stores the representatives sorted lexicographically over both classes
        z = np.load(os.path.join(d5.DATA, f"orbits5_{which}_{group}.npz"))
        if sorted(map(tuple, z["reps"].tolist())) != sorted(map(tuple, reps.tolist())):
            problems.append("orbit reduction: the stored representatives differ from the orbits5 record")
    keyset = set()
    for s0 in range(0, len(reps), 50000):
        blk = reps[s0:s0 + 50000]
        hi, lo, st = orbits5.canon_chunk_coset(blk)
        back = orbits5.decode(hi, lo)
        if not (back == np.sort(blk, axis=1)).all():
            problems.append("orbit reduction: a stored representative is not canonical under the group")
            break
        keyset.update(zip(hi.tolist(), lo.tolist()))
    sizes = np.array(red["B_orbit_sizes"] + red["C_orbit_sizes"], dtype=np.int64)
    if len(sizes) != len(reps):
        problems.append("orbit reduction: orbit size list length differs from the representative count")
    rng = np.random.default_rng(seed)
    parts = sorted(glob.glob(os.path.join(d5.DATA, "lists5_parts", "*.json")))
    picked = [f for f in parts if os.path.basename(f).split("_")[0] in ("R1", "R2", "R3", "R1p", "repeated")]
    picked = [f for f in picked if os.path.basename(f).startswith(("R1p", "repeated"))] + \
        [f for f in picked if os.path.basename(f).startswith(("R1_", "R2_", "R3_"))]
    chosen = picked[:2] + [f for f in rng.choice(picked[2:], size=min(3, max(0, len(picked) - 2)), replace=False)] if picked else []
    n_checked = 0
    for fn in chosen:
        route, covers, kap = orbits5.read_part(fn)
        take = covers if len(covers) <= sample else covers[rng.choice(len(covers), size=sample, replace=False)]
        hi, lo, st = orbits5.canon_chunk_coset(take)
        missing = sum(1 for k in zip(hi.tolist(), lo.tolist()) if k not in keyset)
        n_checked += len(take)
        if missing:
            problems.append(f"orbit reduction: {missing} of {len(take)} items of {os.path.basename(fn)} canonicalize "
                            f"outside the stored representatives")
    orig = lists["inputs"].get("original_lists5")
    opath = os.path.join(d5.DATA, f"lists5_{which}.json")
    if orig and os.path.exists(opath):
        raw = open(opath, "rb").read()
        m = raw.rfind(b'"sha256": "')
        if raw[m + 11:m + 75].decode() != orig["sha256"]:
            problems.append("orbit reduction: the original lists file differs from the recorded sha256")
    print(f"orbit reduction re-checked in {time.time() - t0:.0f}s: group {group} order {len(G)}, {len(reps)} representatives "
          f"canonical, {n_checked} sampled original items from {len(chosen)} part files inside the representative set")


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("which", choices=["D72"])
    ap.add_argument("--partition", default=None)
    ap.add_argument("--results-dir", default=None)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--partial", action="store_true")
    ap.add_argument("--no-reenumerate", action="store_true")
    ap.add_argument("--recheck", type=int, default=3)
    ap.add_argument("--recheck-seed", type=int, default=20261003)
    ap.add_argument("--recheck-dir", default=None)
    a = ap.parse_args(argv[1:])
    cm.lower_priority()
    which = a.which
    part_path = a.partition or os.path.join(d5.DATA, f"partition5_{which}.json")
    results_dir = a.results_dir or d5.RESULTS5
    problems = []
    try:
        part = cm.load_hashed(part_path, "partition")
    except (OSError, ValueError) as exc:
        print(f"NOT PASSED: {exc}")
        return 1
    if not part.get("complete"):
        problems.append("the partition is partial")
    geom = cm.geometry(which)
    print(f"partition {os.path.relpath(part_path, cm.ROOT)}: {part['target']} rank {part['rank']}, {part['batches']} "
          f"batches, {len(part['items'])} items {part['items_by_stage']}, covers {part['covers_by_stage']}, "
          f"sha256 {part['sha256'][:16]}")
    check_inputs(which, part, not a.no_reenumerate, problems)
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
        t = tot.setdefault(s, {"batches": 0, "covers": 0, "hits": 0, "cpu_s": 0.0, "undecided": 0})
        t["batches"] += 1
        t["covers"] += r["covers"]
        t["hits"] += r["hit_count"]
        t["cpu_s"] += r.get("cpu_s", 0.0)
        t["undecided"] += len(r.get("undecided", []))
    print(f"batches present {len(records)}/{part['batches']}" + (f", missing {len(missing)}" if missing else ""))
    for s, t in sorted(tot.items()):
        n = part["covers_by_stage"][s]
        print(f"stage {s}: {t['batches']} batches, {t['covers']}/{n} covers, {t['hits']} hits, {t['undecided']} undecided, "
              f"{t['cpu_s'] / 3600:.2f} CPU-h ({t['cpu_s'] / max(1, t['covers']):.2f}s per cover, projected "
              f"{t['cpu_s'] / max(1, t['covers']) * n / 3600:.1f} CPU-h)")
    for p in problems[:50]:
        print(f"PROBLEM: {p}")
    if found:
        idx, h = found[0]
        print(f"DECOMPOSITION FOUND: D(7,2) lies in the span of {h['terms_count']} stabilizer states (batch {idx}, base "
              f"{h['cover']} + {h['hidden']} hidden, residual {h['residual']:.2e}); chi(D(7,2)) <= 5; {len(found)} such hit(s)")
        return 2
    if missing and not a.partial:
        print(f"NOT PASSED: {len(missing)} batch(es) missing, first {missing[:10]}")
        return 1
    if problems:
        print(f"NOT PASSED: {len(problems)} problem(s)")
        return 1
    if a.dry_run:
        print("dry run: re-runs skipped; NOT PASSED")
        return 1 if missing else 0
    pool = sorted(records)
    n = min(a.recheck, len(pool))
    rng = np.random.default_rng(a.recheck_seed)
    picks = sorted(int(pool[x]) for x in rng.choice(len(pool), size=n, replace=False)) if n else []
    out_dir = a.recheck_dir or tempfile.mkdtemp(prefix=f"dicke_{which}_rank5_recheck_")
    print(f"seed: {a.recheck_seed}")
    print(f"re-running {n} batch(es): {picks} -> {out_dir}")
    bad = []
    for idx in picks:
        cmd = ["nice", "-n", "19", sys.executable, os.path.join(cm.HERE, "batch5.py"), which, str(idx),
               "--partition", part_path, "--out-dir", out_dir, "--force"]
        t0 = time.time()
        proc = subprocess.run(cmd, cwd=cm.ROOT, capture_output=True, text=True)
        path = os.path.join(out_dir, f"batch_{idx}.json")
        if proc.returncode not in (0, 2) or not os.path.exists(path):
            bad.append(idx)
            print(f"  batch {idx}: re-run failed (exit {proc.returncode}) {proc.stderr[-300:]}")
            continue
        new = json.load(open(path))
        diffs = compare_decisions(records[idx], new)
        h_old, h_new = content_sha256(records[idx]), content_sha256(new)
        same = not diffs and h_old == h_new
        print(f"  batch {idx}: {time.time() - t0:.0f}s, content hash stored {h_old[:16]} re-run {h_new[:16]} "
              f"{'MATCH' if same else 'DIFFER'}; decision fields {'equal' if not diffs else 'DIFFER'}")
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
    print(f"AGGREGATE PASSED {which} rank 5")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
