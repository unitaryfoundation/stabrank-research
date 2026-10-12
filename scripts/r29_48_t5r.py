"""Route 48: depth counts over all bases of the T^5 spans (route 35's code, unchanged).
usage: scripts/r29_48_t5r.py rec|q1   (rec: the 18-ray recursion span, watchdog; q1: the 10-ray
restriction x_2 = 0 of the QPG T^6 decomposition, quick)
"""
import sys, itertools, collections
import numpy as np
import r29_35_big as B
from r29_35_lib import sigma_and_amax, full_code, basis_depth, smith_exponents, tpm, I4

if sys.argv[1] == "rec":
    st = B.recursion([np.array([0, -1]), np.array([-1, 0])], 1)
else:
    c6 = B.cat6_terms(); q6 = c6 + [B.C1(s, 6) for s in c6]
    st = [B.restrict(s, 6, 1, 0) for s in q6]
r = sigma_and_amax(st, return_sigma=True)
rays = [full_code(col, r["atom"]) for col in r["sigma"]]
tp, tm = tpm(5); cnt = collections.Counter()
for Bs in itertools.combinations(range(len(rays)), 6):
    sts = [rays[j] for j in Bs]
    res = basis_depth(sts, tp, tm, check_norm=False)
    if res is None:
        continue
    ex = smith_exponents([[I4[c] if c >= 0 else (0, 0) for c in s] for s in sts])
    cnt[(res["d"], res["ep"], res["em"], sum(ex) == sum(r["exps"]))] += 1
print(sys.argv[1], "rays", len(rays), "exps", r["exps"], "bases", sum(cnt.values()))
print("(d, e+, e-, lattice-maximal): count", dict(cnt), flush=True)
