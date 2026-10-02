"""Census of the base covers for the deep stage (three sliced qubits, base
point 000) and the matching rate.

    python step_l_census.py D72 3                 # full 3-covers of D(4,2), all pivots
    python step_l_census.py D72 4 --pivots a b    # full 4-covers, pivots a..b-1 of the orbit list
    python step_l_census.py W7 3
    python step_l_census.py W7 4 --pivots a b
    python step_l_census.py D72 match FILE N      # matcher at 000 on N covers of FILE (rank 4)

The base at 000 is a full v-cover of the 000-slice target (D(4,2) for
D(7,2), W_4 for W_7), v in {2, 3, 4}, over the 36,720 four-qubit states,
one per orbit of the admissible group (pivot from one orbit representative,
partner minimal in its stabilizer orbit, members in orbits at or above the
pivot's, as in the H^6 enumeration). Independent covers are the stage A
list; the dependent ones (rank below v) come from the routes of
`dependent_covers` (a full 3-cover plus a state of its span; for v = 4
also a 2-cover plus two states of its span or plus a pair parallel modulo
it), run here for v = 3 from the complete pair list.

Writes data/census_<which>_<v>[_a_b].json with the covers and timings.
"""
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402

which, mode = sys.argv[1], sys.argv[2]
t0 = time.time()
geom = dc.Geometry(7, 2, 3) if which == "D72" else dc.Geometry(7, 1, 3)
D4 = dl.load_dictionary(4)
E = dc.DickeCoverEnumerator(geom, 0, D=D4, verbose=False)
print(f"{geom.label()} along 3 qubits, base 000 -> {geom.slice_label(0)}: {E.N} states, {E.info['orbits']} pivot "
      f"orbits, group generators {len(E.gens)}; {time.time() - t0:.1f}s", flush=True)
OUT = os.path.join(dl.HERE, "data")

if mode in ("3", "4"):
    r = int(mode)
    if "--pivots" in sys.argv:
        j = sys.argv.index("--pivots")
        lo, hi = int(sys.argv[j + 1]), int(sys.argv[j + 2])
    else:
        lo, hi = 0, len(E.reps)
    pivots = [int(p) for p in E.reps[lo:hi]]
    found = set()
    ncand = 0
    times = []
    for m, i in enumerate(pivots):
        t = time.time()
        got, nc = E.covers(r, pivots=[i])
        found.update(got)
        ncand += nc
        times.append(time.time() - t)
        if m < 5 or m % 25 == 0 or times[-1] > 5:
            print(f"  pivot {lo + m} (state {i}): {len(got)} covers, {nc} candidates, {times[-1]:.1f}s; "
                  f"total {len(found)}", flush=True)
    covers = sorted(found)
    indep = [c for c in covers if E.rank_mod2(c, False) == r]
    dep = [c for c in covers if E.rank_mod2(c, False) < r]
    rec = {"which": which, "r": r, "pivots": [lo, hi], "n_pivots_total": len(E.reps), "covers": [list(c) for c in covers],
           "independent": len(indep), "dependent_found_by_kernel": len(dep), "candidates": ncand,
           "seconds": sum(times), "seconds_per_pivot": times}
    if r == 3 and lo == 0 and hi == len(E.reps):
        # dependent full 3-covers: a full 2-cover plus a state of its span
        t = time.time()
        c2 = E.covers2()
        dep3 = set()
        for T in c2:
            for x in E.in_span(T):
                idx = tuple(sorted(T + (x,)))
                if E.is_full(idx):
                    dep3.add(idx)
        rec["covers2"] = [list(c) for c in c2]
        rec["dependent3_from_pairs"] = sorted(list(c) for c in dep3)
        print(f"  {len(c2)} full 2-covers (complete); {len(dep3)} dependent full 3-covers from their spans, "
              f"{time.time() - t:.1f}s")
    tag = f"_{lo}_{hi}" if (lo, hi) != (0, len(E.reps)) else ""
    path = os.path.join(OUT, f"census_{which}_{r}{tag}.json")
    with open(path, "w") as f:
        json.dump(rec, f)
    print(f"{geom.label()} full {r}-covers of {geom.slice_label(0)}: {len(covers)} from pivots {lo}..{hi - 1} of "
          f"{len(E.reps)} ({len(indep)} independent, {len(dep)} dependent found by the kernel), {ncand} modular "
          f"candidates, {sum(times):.0f}s ({np.mean(times):.2f}s per pivot, max {np.max(times):.1f}s); wrote {path}")

elif mode == "match":
    path, count = sys.argv[3], int(sys.argv[4])
    rec = json.load(open(path))
    covers = [tuple(c) for c in rec["covers"]]
    rng = np.random.default_rng(3)
    pick = rng.choice(len(covers), size=min(count, len(covers)), replace=False)
    M = dc.DickeSliceMatcher(E)
    rank = rec["r"]
    times, hist, hits_all = [], {}, []
    for k, idx in enumerate(sorted(pick)):
        cover = covers[idx]
        t = time.time()
        hits, st = M.run(cover, 0)
        times.append(time.time() - t)
        key = ",".join(str(v) for v in st["coord_solutions"])
        hist[key] = hist.get(key, 0) + 1
        good = [h for h in hits if dc.genuine(h, rank)]
        hits_all += good
        if good or st["refused"] or k < 3 or times[-1] > 5:
            print(f"  cover {cover}: kappa {st['kappa']}, coord {st['coord_solutions']}, joined {st['joined']}, "
                  f"types {st['types']}, {len(good)} genuine rank-{rank} hits, refused {st['refused']}, "
                  f"{times[-1]:.2f}s", flush=True)
    print(f"{geom.label()} matcher at 000 on {len(pick)} full {rank}-covers (all visible): mean {np.mean(times):.3f}s, "
          f"median {np.median(times):.3f}s, max {np.max(times):.2f}s per cover; {len(hits_all)} genuine hits; "
          f"coordinate-slice solution histogram {hist}")
    if hits_all:
        h = hits_all[0]
        print(f"  first hit: rank {h['rank']}, residual {h['residual']:.1e}, coefficients {np.round(h['coeffs'], 4)}")
print(f"total {time.time() - t0:.0f}s")
