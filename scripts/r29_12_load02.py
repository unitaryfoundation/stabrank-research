#!/usr/bin/env python3
"""Round 29 route 12: re-evaluate a route-02 chain dump (data/r29_02_chain_*.txt) with the round-28
support enumerator (r28_02_exact_support.sigma_amax_support, restrict=True), not route 02's code;
also checks that sum(coefficient * piece) is an integral vector (the presented target).
usage: python scripts/r29_12_load02.py DUMPFILE"""
import sys, os
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r28_02_exact_support import sigma_amax_support

lines = [l.split() for l in open(sys.argv[1]) if l.strip() and not l.startswith("#")]
n = int(open(sys.argv[1]).readlines()[1].split()[2])
N = 1 << n
states, tot = [], {}
I4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]
for l in lines:
    c = Fr(l[0])
    s = np.full(N, -1, dtype=np.int64)
    for tok in l[1:]:
        x, e = (int(v) for v in tok.split(":"))
        s[x] = e
        re, im = tot.get(x, (Fr(0), Fr(0)))
        tot[x] = (re + c * I4[e][0], im + c * I4[e][1])
    states.append(s)
nz = {x: v for x, v in tot.items() if v != (0, 0)}
integral = all(v[0].denominator == 1 and v[1].denominator == 1 for v in nz.values())
print("n=%d M=%d target support %d integral=%s values=%s" % (n, len(states), len(nz), integral,
      sorted(set(nz.values()))), flush=True)
res = sigma_amax_support(states, restrict=True)
print({k: res[k] for k in ("M", "K", "nsigma", "amax", "nflats_checked")}, "exps_top", res["exps"][-3:],
      "exps_B_top", res["exps_B"][-2:], flush=True)
