#!/usr/bin/env python3
"""Round 29 route 12: third check - route 02's ray enumerator (r29_02_rays.sigma_amax_rays) on the
two-strand chains built by the referee's own constructor (r29_12_verify.build).
usage: python scripts/r29_12_route02.py L explicit|rand|degen seed trials"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r29_12_verify import build
from r29_02_rays import sigma_amax_rays

L, mode, seed, trials = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed)
done = 0
for tr in range(1000):
    if done >= trials:
        break
    ch = build(L, mode, rng)
    if not isinstance(ch, dict):
        continue
    done += 1
    N = 1 << ch["n"]
    arrs = [np.array([(-1 if x not in p else (0 if p[x] == 1 else 2)) for x in range(N)], dtype=np.int64)
            for p in ch["P"]]
    res = sigma_amax_rays(arrs)
    print("trial %d L=%d %s: n=%d M=%d nsigma=%d amax=%s exps_top=%s exps_B_top=%s closed=%d" %
          (tr, L, mode, ch["n"], len(arrs), res["nsigma"], res["amax"], res["exps"][-3:],
           res["exps_B"][-2:], res["stats"]["closed"]), flush=True)
