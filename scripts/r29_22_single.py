"""r29_22_single.py -- validation of the lift machinery on one factor: all 2-term
decompositions of w_k = 1_{e2=0} on k qubits (w_2 = u', w_3 = u, w_{n0-1} = t_2^{(n0)} on the odd
hyperplane), k = 2..KMAX, by S0373(4) lifts from the brute-force list at k = 2; spans, |Sigma|,
a_max, e_min(V, w_k).  Expected: 15 rigid spans at k = 3 (round 28 route 03 Section 2.2) and
e_min(w_k) = 0 for k <= 5, = 2 for k = 6 (S0182 with n = k + 1).
Usage: python scripts/r29_22_single.py KMAX
"""
import sys, time, itertools
import numpy as np
sys.path.insert(0, 'scripts')
from r26_01_stab import enum_stab, exact_rank
from r28_03_lift import coefficients
from r29_22_lib import lift, wvec, ray_norm, rkey, depth, span_key


def lift_all(decs, b):
    out = {}
    for states, Dc, D in decs:
        for vs in lift(states, Dc, D, b):
            new = [np.concatenate([u, v]) for u, v in zip(states, vs)]
            key = frozenset(rkey(s) for s in new)
            if key not in out:
                out[key] = (new, Dc, D)
    return list(out.values())


def spans_of(decs, t):
    sp = {}
    for states, Dc, D in decs:
        res = depth(states, t)
        key = span_key(res[4], res[5])
        sp.setdefault(key, res[:4])
    return sp


if __name__ == '__main__':
    kmax = int(sys.argv[1])
    t0 = time.time()
    S2 = enum_stab(2)
    w2 = wvec([0, 0])
    decs = []
    for i, j in itertools.combinations(range(len(S2)), 2):
        if exact_rank([S2[i], S2[j]]) == 2 and exact_rank([S2[i], S2[j], w2]) == 2:
            D, Dc = coefficients([S2[i], S2[j]], w2)
            if all(abs(c) > 0.5 for c in Dc):
                decs.append(([S2[i], S2[j]], Dc, D))
    for k in range(2, kmax + 1):
        t = wvec([0] * k)
        if k > 2:
            b = t[2 ** (k - 1):]
            decs = lift_all(decs, b)
        for states, Dc, D in decs:
            tot = sum(c * s for c, s in zip(Dc, states))
            assert np.allclose(tot, D * t)
        sp = spans_of(decs, t)
        print("k=%d decompositions %d spans %d" % (k, len(decs), len(sp)), flush=True)
        from collections import Counter
        print("   (|Sigma|, a_max, e):", sorted(Counter(v[:3] for v in sp.values()).items()),
              "e_min(w_k) =", min(v[2] for v in sp.values()), "time %.1fs" % (time.time() - t0),
              flush=True)
