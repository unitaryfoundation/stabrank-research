"""Per-base rates of the two-pass matcher (pauli_match.PauliMatcher) on
samples of the deep-stage items, for the cost projection of NOTES.md
section 7.

    python step_q_pauli_rates.py D72|W7 [--n N] [--cap S] [--seed S] [--stages A,H3,H3rep,H3dep]

Samples N items per stage from the census and degenerate-list files (stage
A: independent full 4-covers of the sampled census; H3: independent
3-covers plus one hidden term; H3rep: the (a, a, b) multisets; H3dep: the
dependent 3-covers), runs the matcher under a per-base SIGALRM cap, and
prints mean, median, and maximum seconds, the over-cap count, and the hit
counts (a D(7,2) hit would be a decomposition; none is expected).
"""
import json
import os
import signal
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import deep_common as cm  # noqa: E402
import dicke_cover as dc  # noqa: E402
import dicke_lib as dl  # noqa: E402
import pauli_match as pm  # noqa: E402


def arg(name, default, cast=str):
    return cast(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


which = sys.argv[1]
n_per = arg("--n", 10, int)
cap = arg("--cap", 60.0, float)
seed = arg("--seed", 7, int)
stages = arg("--stages", "A,H3,H3rep,H3dep").split(",")
rng = np.random.default_rng(seed)
t0 = time.time()
geom = cm.geometry(which)
E = dc.DickeCoverEnumerator(geom, 0, D=dl.load_dictionary(4))
M = pm.PauliMatcher(E)
deg = cm.load_degenerate(which)
c3 = json.load(open(os.path.join(cm.DATA, f"census_{which}_3.json")))
covers4 = []
for fn in cm.census_files(which, 4):
    covers4 += [tuple(c) for c in json.load(open(fn))["covers"]]
pools = {"A": [(tuple(c), 0) for c in covers4],
         "H3": [(tuple(c), 1) for c in c3["covers"]],
         "H3rep": [(tuple(c), 1) for c in deg["repeated3"]],
         "H3dep": [(tuple(c), 1) for c in deg["dependent3"]]}
print(f"{which}: pools A {len(pools['A'])}, H3 {len(pools['H3'])}, H3rep {len(pools['H3rep'])}, "
      f"H3dep {len(pools['H3dep'])}; setup {time.time() - t0:.0f}s", flush=True)
signal.signal(signal.SIGALRM, lambda s, f: (_ for _ in ()).throw(TimeoutError()))
for stage in stages:
    pool = pools[stage]
    if not pool:
        continue
    pick = [pool[i] for i in rng.choice(len(pool), size=min(n_per, len(pool)), replace=False)]
    times, over, hits = [], 0, 0
    for cover, hidden in pick:
        signal.setitimer(signal.ITIMER_REAL, cap)
        t = time.time()
        try:
            h, st = M.run(cover, hidden)
            timed = False
        except TimeoutError:
            h, st, timed = [], {}, True
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)
        dt = time.time() - t
        good = [x for x in h if dc.genuine(x, 4)]
        hits += len(good)
        if timed:
            over += 1
        else:
            times.append(dt)
        print(f"  {stage} {cover} + {hidden}: {'OVER CAP' if timed else f'{dt:.2f}s'}, "
              f"{len(good)} genuine hits, skeletons {st.get('skeletons')}, patterns {st.get('presence_patterns')}, "
              f"branches {st.get('branches')}", flush=True)
    if times:
        print(f"{stage}: {len(times)} finished, {over} over the {cap:.0f}s cap; {np.mean(times):.2f}s mean, "
              f"{np.median(times):.2f}s median, {np.max(times):.1f}s max; {hits} genuine hits", flush=True)
    else:
        print(f"{stage}: 0 finished, {over} over the {cap:.0f}s cap", flush=True)
print(f"total {time.time() - t0:.0f}s")
