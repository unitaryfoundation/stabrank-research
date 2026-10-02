"""One batch of the deep stage of the rank-4 exclusion of D(7,2) or W_7.

    batch.py D72|W7 K [--partition P] [--out-dir D] [--force] [--cover-cap S]
                      [--matcher hybrid|pauli|hidden] [--bc-matcher hybrid|slice|hidden]
                      [--first-cap S] [--second-cap S] [--overrides FILE] [--verbose]

Batch K of the partition is a list of items (stage, visible cover at 000,
hidden count). Stages A and H3 run, by default, the hidden-term matcher
(hidden_match.HiddenMatcher, interleaved order) under --first-cap seconds,
then, when it exceeds that cap, the two-pass matcher for Pauli-related
covers (pauli_match.PauliMatcher, NOTES.md section 7) under --second-cap
seconds, then, when that times out as well, the hidden-term matcher again
under what is left of the cover cap (NOTES.md 8.7: on a base with two
visible states of equal coefficient modulus and the same support the
two-pass matcher's pointwise pruning is empty while the hidden matcher
needs a few minutes); all are complete searches, so any result decides
the item, and the hand-offs are recorded under `fallbacks` (--matcher
pauli or hidden selects one matcher alone; --second-cap 0 gives the
two-pass matcher the whole cover cap). Stage H2 runs the hidden-term
matcher. Stages B and C run, by default, the slice matcher of the H^6
pipeline with the Dicke rhs table (dicke_cover.DickeSliceMatcher,
coefficient families and blocks) under --first-cap seconds and, when it
exceeds that cap or raises UnpinnedFamily (a base whose blocks choose
linearly dependent translates, so that the split of a slice residual
between the blocks is a family the reconstruction cannot use), the
hidden-term matcher with no hidden term under the cover cap, which carries
the repeated copies' coefficients as family parameters; both are complete
searches, the fallback and its reason are recorded under `fallbacks`, and
--bc-matcher slice or hidden selects one of them alone. Every hit
is re-decided exactly from its phase codes (deep_common.decide_terms: the
target against the span of the terms mod 2013265921 and numerically). For
D(7,2) a hit with the target in the span of four independent terms with
nonzero coefficients is a rank-4 decomposition: the batch prints
DECOMPOSITION FOUND on its last line and exits 2. For W_7 such hits are
expected (chi(W_7) = 4) and are recorded for the lift to W_9; the batch
exits 0. A refused run, a run that raised (including one over --cover-cap
seconds), or a hit on which the two decisions disagree is recorded under
`undecided`, which fails the batch (exit 1) and the aggregate.

--overrides FILE gives per-item settings: a JSON list of {"cover": [...],
"hidden": h, "matcher": "pauli"|"hidden"|"hybrid" (stages B and C:
"slice"|"hidden"|"hybrid"), "cover_cap": s, optional "first_cap",
"second_cap"}; an item whose sorted cover and hidden count match an entry
runs with those settings, every other item with the batch defaults, and
the record stores the file's entries and the settings applied under
`overrides`, after the deterministic hash (the hash is independent of
them, like the timing fields; `matcher_used` and `fallbacks` are inside
the hash, as before).

Output: <out-dir>/batch_<K>.json, skipped when present (--force overwrites);
the deterministic part is hashed as `deterministic_sha256`, the whole
record as `sha256`, as in research/h6_rank5/batch.py.
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import platform
import signal
import socket
import sys
import time
import traceback

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deep_common as cm  # noqa: E402
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
import hidden_match as hm  # noqa: E402
import pauli_match as pm  # noqa: E402
from slice_cover import UnpinnedFamily  # noqa: E402


class CoverTimeout(Exception):
    pass


def override_key(cover, hidden):
    return (tuple(sorted(int(u) for u in cover)), int(hidden))


def load_overrides(path):
    """--overrides FILE: a JSON list of {"cover": [...], "hidden": h, "matcher":
    pauli|hidden|hybrid, "cover_cap": s, optional "first_cap", "second_cap"};
    returns {(sorted cover, hidden): entry}. For stages B and C "matcher"
    selects the --bc-matcher path (hybrid|slice|hidden; pauli is not a
    stage B/C matcher and is rejected there at run time)."""
    if not path:
        return {}
    with open(path) as f:
        entries = json.load(f)
    out = {}
    for e in entries:
        if e.get("matcher") not in (None, "pauli", "hidden", "hybrid", "slice"):
            raise ValueError(f"override {e}: unknown matcher")
        out[override_key(e["cover"], e.get("hidden", 0))] = e
    return out


def run_item(HM, SM, stage, cover, hidden, geom, rec, numerics, cap, PM=None, matcher="hybrid", first_cap=60.0,
             bc_matcher="hybrid", second_cap=120.0, overrides=None, applied=None):
    ov = (overrides or {}).get(override_key(cover, hidden))
    if ov is not None:
        # per-item settings (NOTES.md 8.9): matcher and caps of this item only
        if stage in ("A", "H3", "H2"):
            matcher = ov.get("matcher", matcher)
        else:
            bc_matcher = ov.get("matcher", bc_matcher)
            if bc_matcher == "pauli":
                raise ValueError(f"override for {cover}: the two-pass matcher does not run stages B and C")
        cap = float(ov.get("cover_cap", cap))
        first_cap = float(ov.get("first_cap", first_cap))
        second_cap = float(ov.get("second_cap", second_cap))
        if applied is not None:
            applied.append({"stage": stage, "cover": [int(u) for u in cover], "hidden": int(hidden),
                            "matcher": matcher if stage in ("A", "H3", "H2") else bc_matcher, "cover_cap": cap,
                            "first_cap": first_cap, "second_cap": second_cap})
    used = matcher
    t_item = time.time()
    try:
        if stage in ("A", "H3") and matcher in ("hybrid", "hidden"):
            try:
                if cap or matcher == "hybrid":
                    signal.setitimer(signal.ITIMER_REAL, min(cap, first_cap) if cap and matcher == "hybrid"
                                     else (first_cap if matcher == "hybrid" else cap))
                hits, st = HM.run(cover, hidden)
                hist_key = ",".join(str(v) for v in st["point_solutions"])
                used = "hidden"
            except CoverTimeout:
                if matcher != "hybrid":
                    raise
                signal.setitimer(signal.ITIMER_REAL, 0)
                # Second leg: the two-pass matcher under --second-cap (0: the
                # cover cap, the section 7.3 behavior). Third leg: on an
                # equal-modulus same-support pair the pointwise table of the
                # two-pass matcher prunes nothing (NOTES.md 7.2, 8.7) while
                # the hidden matcher needs a few minutes, so when the second
                # leg times out the hidden matcher runs again under what is
                # left of the cover cap; the hand-offs are recorded.
                second = min(second_cap, cap) if cap and second_cap else (second_cap or cap)
                if second:
                    signal.setitimer(signal.ITIMER_REAL, second)
                try:
                    hits, st = PM.run(cover, hidden)
                    hist_key = f"skeletons {st['skeletons']}"
                    used = "pauli"
                except CoverTimeout:
                    if not second_cap:
                        raise
                    signal.setitimer(signal.ITIMER_REAL, 0)
                    rec["fallbacks"].append({"stage": stage, "cover": [int(u) for u in cover], "hidden": hidden,
                                             "reason": f"CoverTimeout: hidden matcher over the {first_cap:.0f}s first "
                                                       f"cap, two-pass matcher over the {second:.0f}s second cap"})
                    if cap:
                        remaining = cap - (time.time() - t_item)
                        if remaining <= 0:
                            raise CoverTimeout(f"over the {cap:.0f}s cover cap")
                        signal.setitimer(signal.ITIMER_REAL, remaining)
                    hits, st = HM.run(cover, hidden)
                    hist_key = ",".join(str(v) for v in st["point_solutions"])
                    used = "hidden->pauli->hidden"
        elif stage in ("A", "H3") and matcher == "pauli":
            if cap:
                signal.setitimer(signal.ITIMER_REAL, cap)
            hits, st = PM.run(cover, hidden)
            hist_key = f"skeletons {st['skeletons']}"
        elif stage == "H2":
            if cap:
                signal.setitimer(signal.ITIMER_REAL, cap)
            hits, st = HM.run(cover, hidden)
            hist_key = ",".join(str(v) for v in st["point_solutions"])
            used = "hidden"
        elif bc_matcher == "hidden":
            if cap:
                signal.setitimer(signal.ITIMER_REAL, cap)
            hits, st = HM.run(cover, 0)
            hist_key = ",".join(str(v) for v in st["point_solutions"])
            used = "hidden"
        else:
            # Stages B and C: the slice matcher, and with --bc-matcher hybrid
            # the hidden matcher with no hidden term takes over when the slice
            # matcher exceeds --first-cap seconds or raises UnpinnedFamily.
            # The two cases where the slice matcher does not finish are the
            # Pauli-related bases: the coordinate join explodes (65^3 states
            # on (1285, 5211, 5211, 7961), the join explosion of NOTES.md
            # 5.4 item 5 in the repeated setting), or the blocks of the (2, 2)
            # multisets a, a, b, b choose linearly dependent translates, so
            # the split of a slice residual between the blocks is a family
            # the reconstruction cannot use. The hidden matcher enumerates
            # the same item with the copies' coefficients as family
            # parameters and is a complete search, so its result decides the
            # item; the fallback and its reason are recorded.
            hybrid = bc_matcher == "hybrid"
            if cap or hybrid:
                signal.setitimer(signal.ITIMER_REAL, min(cap, first_cap) if cap and hybrid
                                 else (first_cap if hybrid else cap))
            try:
                hits, st = SM.run(cover, 0)
                hist_key = ",".join(str(v) for v in st["coord_solutions"])
                used = "slice"
            except (CoverTimeout, UnpinnedFamily) as exc:
                if not hybrid:
                    raise
                signal.setitimer(signal.ITIMER_REAL, 0)
                reason = (f"CoverTimeout: slice matcher over the {first_cap:.0f}s first cap"
                          if isinstance(exc, CoverTimeout) else f"UnpinnedFamily: {exc}")
                rec["fallbacks"].append({"stage": stage, "cover": [int(u) for u in cover], "reason": reason})
                if cap:
                    signal.setitimer(signal.ITIMER_REAL, cap)
                hits, st = HM.run(cover, 0)
                hist_key = ",".join(str(v) for v in st["point_solutions"])
                used = "slice->hidden"
    except Exception as exc:                        # noqa: BLE001
        # the whole traceback: the pod's batch 310 record kept only the last
        # three lines (two numpy frames and the message), which did not
        # identify the caller
        rec["undecided"].append({"stage": stage, "cover": [int(u) for u in cover], "hidden": hidden,
                                 "reason": f"{type(exc).__name__}: {exc}",
                                 "traceback": traceback.format_exc().splitlines()})
        return
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    rec["matcher_used"][used] = rec["matcher_used"].get(used, 0) + 1
    if st["refused"]:
        rec["refused"] += 1
        rec["undecided"].append({"stage": stage, "cover": [int(u) for u in cover], "hidden": hidden,
                                 "reason": "refused: the matcher found a dead visible coefficient"})
        return
    rec["matched"] += 1
    rec["solution_hist"][hist_key] = rec["solution_hist"].get(hist_key, 0) + 1
    for h in hits:
        det, num = cm.hit_record(h, stage, cover, hidden, geom)
        rec["hits"].append(det)
        numerics.append(num)
        if not det["agree"]:
            rec["undecided"].append({"stage": stage, "cover": det["cover"], "hidden": hidden,
                                     "reason": "modular and numeric decisions of a hit disagree",
                                     "hit": len(rec["hits"]) - 1})


def run_batch(which, part, index, verbose, cap, matcher="hybrid", first_cap=60.0, bc_matcher="hybrid",
              second_cap=120.0, overrides_path=None):
    geo = part["batch_geometry"][index]
    assert geo["index"] == index
    geom = cm.geometry(which)
    E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))
    assert E.N == part["N"]
    HM = hm.HiddenMatcher(E, verbose=verbose)
    PM = pm.PauliMatcher(E, verbose=verbose) if matcher in ("pauli", "hybrid") else None
    SM = dc.DickeSliceMatcher(E, verbose=verbose)
    deg = cm.load_degenerate(which, part["degenerate_sha256"])
    rec = {"batch": {"index": index, "stage": geo["stage"], "item_ids": geo["item_ids"], "n_items": len(geo["item_ids"])},
           "which": which, "target": geom.label(), "n1": cm.N1, "rank": cm.RANK, "N": E.N, "matcher": matcher, "bc_matcher": bc_matcher, "first_cap_s": first_cap, "second_cap_s": second_cap,
           "matcher_used": {},
           "partition_sha256": part["sha256"], "degenerate_sha256": deg["sha256"],
           "covers": 0, "matched": 0, "refused": 0, "solution_hist": {},
           "hits": [], "hit_count": 0, "decompositions": 0, "undecided": [], "fallbacks": []}
    numerics = []
    overrides = load_overrides(overrides_path)
    applied = []
    signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(CoverTimeout("over the cover cap")))
    t0 = time.time()
    for k in geo["item_ids"]:
        stage, cover, hidden = part["items"][k]
        assert stage == geo["stage"]
        rec["covers"] += 1
        run_item(HM, SM, stage, tuple(int(u) for u in cover), int(hidden), geom, rec, numerics, cap, PM, matcher,
                 first_cap, bc_matcher, second_cap, overrides, applied)
    rec["hit_count"] = len(rec["hits"])
    rec["decompositions"] = sum(h["decomposition"] for h in rec["hits"])
    rec["deterministic_sha256"] = cm.sha256_json(rec)
    # the overrides are run configuration, stored after the deterministic
    # hash (aggregate.split_record keeps everything before it), so that the
    # hash does not depend on them
    return rec, {"wall_s": time.time() - t0, "hit_numerics": numerics,
                 "overrides": {"file": os.path.relpath(overrides_path, cm.ROOT) if overrides_path else None,
                               "entries": list(overrides.values()), "applied": applied}}


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("which", choices=list(cm.TARGETS))
    ap.add_argument("batch", type=int)
    ap.add_argument("--partition", default=None)
    ap.add_argument("--out-dir", default=None)
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--cover-cap", type=float, default=0.0, help="seconds per cover; over it the cover is undecided")
    ap.add_argument("--matcher", choices=("hybrid", "pauli", "hidden"), default="hybrid",
                    help="matcher for stages A and H3")
    ap.add_argument("--first-cap", type=float, default=60.0,
                    help="hybrid: seconds for the first matcher before the second takes over (stages A and H3: "
                         "hidden then two-pass; stages B and C: slice then hidden)")
    ap.add_argument("--second-cap", type=float, default=120.0,
                    help="hybrid, stages A and H3: seconds for the two-pass matcher before the hidden matcher "
                         "resumes under the rest of the cover cap (0: the two-pass matcher keeps the cover cap)")
    ap.add_argument("--bc-matcher", choices=("hybrid", "slice", "hidden"), default="hybrid",
                    help="matcher for stages B and C: slice matcher under --first-cap then the hidden matcher "
                         "(hybrid, also on UnpinnedFamily), or one of them alone")
    ap.add_argument("--overrides", default=None,
                    help="JSON list of per-item settings {cover, hidden, matcher, cover_cap, first_cap, second_cap}; "
                         "an item whose sorted cover and hidden count match an entry runs with them")
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args(argv[1:])
    cm.lower_priority()
    part = cm.load_hashed(a.partition or os.path.join(cm.DATA, f"partition_{a.which}.json"), "partition")
    out_dir = a.out_dir or os.path.join(cm.RESULTS, a.which)
    path = os.path.join(out_dir, f"batch_{a.batch}.json")
    if os.path.exists(path) and not a.force:
        print(f"{os.path.relpath(path, cm.ROOT)} exists; skipping (--force to redo)")
        return 0
    geo = part["batch_geometry"][a.batch]
    print(f"{a.which} batch {a.batch} of {part['batches']}: stage {geo['stage']}, {len(geo['item_ids'])} items", flush=True)
    started = datetime.datetime.now(datetime.timezone.utc)
    t_all = time.time()
    rec, extra = run_batch(a.which, part, a.batch, a.verbose, a.cover_cap, a.matcher, a.first_cap, a.bc_matcher,
                           a.second_cap, a.overrides)
    ru = os.times()
    rec.update({"wall_s": time.time() - t_all, "cpu_s": ru.user + ru.system,
                "started": started.isoformat(timespec="seconds"),
                "ended": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
                "hostname": socket.gethostname(), "git_commit": cm.git_commit(), "cover_cap_s": a.cover_cap,
                "kernel_version": f"{platform.system()} {platform.release()}", "machine": platform.machine(),
                "python": platform.python_version(), "numpy": np.__version__, "hit_numerics": extra["hit_numerics"],
                "overrides": extra["overrides"]})
    rec["sha256"] = cm.sha256_json(rec)
    os.makedirs(out_dir, exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(rec, f, indent=1)
        f.write("\n")
    os.replace(tmp, path)
    print(f"batch {a.batch}: {rec['covers']} covers, {rec['matched']} matched, {rec['refused']} refused, "
          f"{rec['hit_count']} hits, {rec['decompositions']} rank-4 decompositions, {len(rec['undecided'])} undecided; "
          f"{len(rec['overrides']['applied'])} overridden; "
          f"wall {rec['wall_s']:.0f}s; deterministic sha256 {rec['deterministic_sha256'][:16]}", flush=True)
    if rec["decompositions"] and a.which == "D72":
        h = next(h for h in rec["hits"] if h["decomposition"])
        print(f"DECOMPOSITION FOUND batch {a.batch}: D(7,2) lies in the span of {h['terms_count']} stabilizer states "
              f"(rank {h['rank']}) from base {h['cover']} + {h['hidden']} hidden (stage {h['stage']}); chi(D(7,2)) <= 4",
              flush=True)
        return 2
    if rec["undecided"]:
        print(f"batch {a.batch}: {len(rec['undecided'])} undecided item(s); see {path}", flush=True)
        return 1
    print(f"batch {a.batch} complete; written {os.path.relpath(path, cm.ROOT)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
