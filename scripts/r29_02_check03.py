#!/usr/bin/env python3
"""Round 29 route 02: independent evaluation of route 03's two-strand sign chains
(scripts/r29_03_halving.py, same constructor and random stream) with the closed-flat ray
enumerator r29_02_rays.sigma_amax_rays and the referee lattice code r28_06_lattice.
Usage: python3 scripts/r29_02_check03.py m L trials seed [zero|rand]
"""
import sys, os, random, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r29_03_halving import build
from r29_02_rays import sigma_amax_rays
from r29_02_chain import emin_list
from r28_06_lattice import lattice_data

m, L, trials, seed = (int(a) for a in sys.argv[1:5])
zero = len(sys.argv) > 5 and sys.argv[5] == "zero"
rng = random.Random(seed)
hist = {}
for tr in range(trials):
    ch = build(m, L, rng, zero)
    if ch is None:
        print("trial %d: rejected" % tr, flush=True)
        continue
    t0 = time.time()
    try:
        res = sigma_amax_rays(ch["states"], return_sigma=True)
    except ValueError as e:
        print("trial %d: %s" % (tr, e), flush=True)
        continue
    tk = [{x | (k << m): e for x, e in Z.items()} for k, Z in enumerate(ch["tsets"])]
    ez = emin_list(res, tk) if res["amax"] is not None else None
    lat = None
    if res["amax"] is not None:
        atom = res["atom"]
        K = len(res["sigma"][0])
        gens = [np.array([complex(*e) for e in col]) for col in res["sigma"]]
        tat = np.zeros(K, dtype=np.complex128)
        for x, e in tk[-1].items():
            tat[atom[x]] = e
        ld = lattice_data(gens, [tat])
        lat = (ld["z2_invariants"], ld["a_max"], ld["e_min"])
    key = (len(ch["states"]), res["amax"])
    hist[key] = hist.get(key, 0) + 1
    print("trial %d: n=%d M=%d |Sigma|=%d a_max=%s exps_top=%s expsB_max=%d e_min(t_k)=%s "
          "referee(z2, a_max, e_min t_L)=%s closed=%d %.1fs" %
          (tr, ch["n"], len(ch["states"]), res["nsigma"], res["amax"], res["exps"][-2:],
           max(res["exps_B"]), ez, lat, res["stats"]["closed"], time.time() - t0), flush=True)
print("histogram (M, a_max):", hist, "presented depth", 2 * (L + 1), flush=True)
