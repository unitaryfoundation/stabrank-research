#!/usr/bin/env python3
"""Round 28 route 02, part 4: exact verification of the obstruction example found by
r28_02_rigid_subspans.py (n = 4, M = 5, seed 22, iteration 470): a non-rigid span V with
a_max(V) = 2 while every rigid sub-span spanned by rays of V has a_max <= 1.
Usage: python3 scripts/r28_02_verify_gap.py
"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r26_04_amax import sigma_and_amax
from r26_04_search import state_from
from r28_02_rigid_subspans import rigid_subspan_max, gq_rank, ray_to_state

n = 4
spec = [(9, [4, 3], [2, 1], [(0, 1)]),
        (5, [5, 11, 8, 12], [3, 0, 2, 0], [(1, 2), (1, 3)]),
        (2, [6, 3], [0, 1], [(0, 1)]),
        (2, [3, 12, 14, 9], [2, 0, 2, 0], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        (5, [7, 3], [2, 0], [])]
states = []
for b, basis, a, Bpairs in spec:
    k = len(basis)
    Bd = {(i, j): (1 if (i, j) in Bpairs else 0) for i in range(k) for j in range(i + 1, k)}
    states.append(state_from(n, (b, basis), (a, Bd)))
    print("piece: flat b=%s basis=%s dim %d, phase a=%s B=%s" % (format(b, "04b"), [format(v, "04b") for v in basis], k, a, Bpairs))
res = sigma_and_amax(states, return_sigma=True)
print("V: M=%d |Sigma|=%d exps=%s a_max=%d exps_B=%s" % (res["M"], res["nsigma"], res["exps"], res["amax"], res["exps_B"]))
sigma, atom = res["sigma"], res["atom"]
print("rays of V (support size, in basis):")
for col in sigma:
    st = ray_to_state(col, atom)
    inb = any(all((s >= 0) == (st >= 0)) and all(((s - st) % 4)[s >= 0] == ((s - st) % 4)[s >= 0][0]) for s in states)
    print("   |supp|=%d basis=%s" % (int((st >= 0).sum()), inb))
S = len(sigma)
print("rigid sub-spans spanned by rays (dimension, exps, a_max):")
for d in range(2, 6):
    for sub in itertools.combinations(range(S), d):
        rows = [sigma[j] for j in sub]
        if gq_rank(rows) < d:
            continue
        if any(gq_rank(rows + [sigma[j]]) == d for j in range(S) if j not in sub):
            continue
        r = sigma_and_amax([ray_to_state(sigma[j], atom) for j in sub])
        print("   dim %d rays %s exps %s a_max %s" % (d, sub, r["exps"], r["amax"]))
print("max over rigid sub-spans:", rigid_subspan_max(res, 5))
