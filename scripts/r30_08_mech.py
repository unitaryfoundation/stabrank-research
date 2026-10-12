"""r30_08_mech.py -- which mechanism carries the depth of a rank-attaining span.

mech(states, t): computes Sigma(V) (r29_22_lib.depth), picks among all bases B in Sigma(V) one
of least presented depth (= e_min(V,t) by Nakayama S0101: some basis drawn from Sigma(V) is
lattice-maximal), and classifies its deep terms (coefficient valuation < 0):
  'sieve-pair'  two deep terms with the same support flat (S0110 / S0726);
  '2-cover'     deep terms of valuation -2 covering every point of their union exactly twice
                (S0764), with no same-flat pair;
  'mixed'       otherwise (reported with support sizes and multiplicities).
Returns (e, label, list of (|supp|, valuation)) ; e = 0 gives label 'integral'.
"""
import itertools
import numpy as np
from r29_22_lib import depth, sigma_vectors
from r29_41_exact import solve, vpi


def mech(states, t):
    res = depth(states, t)
    sig = sigma_vectors(res[4], res[5])
    M = len(states)
    best = None
    for B in itertools.combinations(range(len(sig)), M):
        c = solve([sig[i] for i in B], t)
        if c is None:
            continue
        vals = [vpi(z) if z != (0, 0) else 10 ** 6 for z in c]
        e = max(0, -min(vals))
        if best is None or e < best[0]:
            best = (e, B, vals)
        if len(sig) > M + 6 and best[0] == res[2]:
            break
    e, B, vals = best
    assert e == res[2], ("lattice-maximal basis not found", e, res[2])
    if e == 0:
        return 0, "integral", []
    deep = [i for i, v in zip(B, vals) if v < 0]
    supp = [frozenset(np.nonzero(np.abs(sig[i]) > 0.5)[0].tolist()) for i in deep]
    info = [(len(s), v) for s, v in zip(supp, [v for v in vals if v < 0])]
    if len(set(supp)) < len(supp):
        return e, "sieve-pair", info
    mult = {}
    for s in supp:
        for x in s:
            mult[x] = mult.get(x, 0) + 1
    if all(v == -2 for v in vals if v < 0) and set(mult.values()) == {2}:
        return e, "2-cover", info
    return e, "mixed", info
