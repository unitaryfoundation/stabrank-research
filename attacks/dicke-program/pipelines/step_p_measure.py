"""Cost measurements of the deep-stage matchers per base kind (NOTES.md,
section 6), each run under a per-base cap.

    python step_p_measure.py D72|W7 KIND [--count N] [--cap S] [--seed S]

KIND: h1 (independent full 3-covers of the census plus one hidden term),
dep3 (the dependent 3-covers plus one hidden), rep3 (the (a, a, b)
multisets plus one hidden), h2 (the full 2-covers plus two hidden), v4
(independent full 4-covers of the sampled census files, hidden matcher
with no hidden term), b4 (dependent 4-covers, DickeSliceMatcher), c4
(repeated 4-covers with nonzero merged coefficients, DickeSliceMatcher),
cp (cancelling-pair representatives, DickeSliceMatcher). Bases are drawn
at random (seed) from the list; every genuine rank-4 hit is printed (for
D(7,2) it would be a decomposition).
"""
import glob
import json
import os
import signal
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402
import hidden_match as hm  # noqa: E402


def arg(name, default, cast=str):
    return cast(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


which, kind = sys.argv[1], sys.argv[2]
count = arg("--count", 10, int)
cap = arg("--cap", 120.0, float)
rng = np.random.default_rng(arg("--seed", 7, int))
t0 = time.time()
geom = dc.Geometry(7, 2, 3) if which == "D72" else dc.Geometry(7, 1, 3)
E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))
HM = hm.HiddenMatcher(E)
SM = dc.DickeSliceMatcher(E)
deg_path = os.path.join(dl.HERE, "data", f"degenerate_{which}.json")
deg = json.load(open(deg_path)) if os.path.exists(deg_path) else None
c3 = json.load(open(os.path.join(dl.HERE, "data", f"census_{which}_3.json")))

if kind == "h1":
    bases = [(tuple(c), 1, "hidden") for c in c3["covers"] if E.rank_mod2(tuple(c), False) == 3]
elif kind == "dep3":
    bases = [(tuple(c), 1, "hidden") for c in c3["dependent3_from_pairs"]]
elif kind == "rep3":
    bases = [(tuple(c), 1, "hidden") for c in deg["repeated3"]]
elif kind == "h2":
    bases = [(tuple(c), 2, "hidden") for c in c3["covers2"]]
elif kind == "v4":
    bases = []
    for fn in sorted(glob.glob(os.path.join(dl.HERE, "data", f"census_{which}_4_*.json"))):
        bases += [(tuple(c), 0, "hidden") for c in json.load(open(fn))["covers"]]
elif kind == "b4":
    bases = [(tuple(c), 0, "slice") for c in deg["dependent4"]]
elif kind == "c4":
    bases = [(tuple(c), 0, "slice") for c in deg["repeated4"]]
elif kind == "cp":
    bases = [(tuple(c), 0, "slice") for c in deg["cancelling_pairs"]]
else:
    raise SystemExit("unknown kind")
pick = rng.choice(len(bases), size=min(count, len(bases)), replace=False) if len(bases) > count else range(len(bases))
print(f"{geom.label()} {kind}: {len(bases)} bases in the list, running {len(pick)} with cap {cap:.0f}s", flush=True)
signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(TimeoutError()))
times, over, genuine, refused, errors = [], 0, 0, 0, 0
for i in sorted(int(x) for x in pick):
    cover, hidden, mode = bases[i]
    t = time.time()
    signal.setitimer(signal.ITIMER_REAL, cap)
    note = ""
    try:
        if mode == "hidden":
            hits, st = HM.run(cover, hidden)
            note = f"points {st['point_solutions']}, births {st['births']}, memo {st.get('memo_hits')}"
        else:
            hits, st = SM.run(cover, 0)
            note = f"coord {st['coord_solutions']}, kappa {st['kappa']}, blocks {st['blocks']}"
        timed = False
        refused += bool(st["refused"])
    except TimeoutError:
        hits, st, timed = [], {}, True
    except Exception as exc:                                     # noqa: BLE001
        hits, st, timed = [], {}, False
        errors += 1
        note = f"RAISED {type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    dt = time.time() - t
    times.append(dt)
    over += timed
    good = [h for h in hits if dc.genuine(h, 4)]
    genuine += len(good)
    print(f"  {cover} + {hidden}: {'OVER CAP' if timed else f'{len(good)} genuine'}, {note}, {dt:.1f}s", flush=True)
    if good:
        print(f"    DECOMPOSITION: coefficients {np.round(good[0]['coeffs'], 4)}")
fin = [x for x in times if x < cap]
print(f"{geom.label()} {kind}: {len(pick)} bases, {over} over the cap, {refused} refused, {errors} raised, {genuine} genuine "
      f"hits; finished runs {np.mean(fin) if fin else 0:.1f}s mean, {np.median(fin) if fin else 0:.1f}s median, "
      f"{np.max(fin) if fin else 0:.1f}s max; total {time.time() - t0:.0f}s")
