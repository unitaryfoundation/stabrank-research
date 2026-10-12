"""r30_13_sym.py -- referee route 13: symmetric rank sigma(S) of the unions of layers.
The 18 S_n-invariant stabilizer rays (S1664(a)), built here from their weight profiles:
full support i^{c w}(-1)^{d C(w,2)} (8); on even / odd weights (+-1)^{floor(w/2)} (2+2); GHZ
with phase i^l on 1^n (4); the two points (2).  sigma(S) = least k with t_S in the span of k of
them (weight profiles suffice: all are functions of the weight).
Usage: python scripts/r30_13_sym.py n [MYLEVEL.pkl] [ROUTE08LEVEL.pkl]
MYLEVEL.pkl: r30_13_lift output {S: (lo, decs or None)}; ROUTE08LEVEL.pkl: route 08 level
pickle (for the exact chi = 4 cells: lo == hi).
"""
import sys, os, itertools, pickle
from math import comb
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r30_13_lib import tvec, is_symmetric  # noqa: E402


def profiles(n):
    w = np.arange(n + 1)
    P = []
    for c in range(4):
        for d in range(2):
            P.append((1j) ** (c * w) * (-1.0) ** (d * (w * (w - 1) // 2)))
    for par in (0, 1):
        for sg in (0, 1):
            P.append(np.where(w % 2 == par, (-1.0) ** (sg * (w // 2)), 0))
    for l in range(4):
        v = np.zeros(n + 1, complex)
        v[0], v[n] = 1, 1j ** l
        P.append(v)
    for j in (0, n):
        v = np.zeros(n + 1, complex)
        v[j] = 1
        P.append(v)
    return np.array(P, complex)


def sigma_all(n):
    P = profiles(n)
    sig = {}
    targets = [frozenset(S) for k in range(1, n + 2) for S in itertools.combinations(range(n + 1), k)]
    V = np.array([[1.0 if j in S else 0.0 for j in range(n + 1)] for S in targets]).T
    for k in range(1, 7):
        for B in itertools.combinations(range(18), k):
            M = P[list(B)].T
            if np.linalg.matrix_rank(M, tol=1e-9) < k:
                continue
            C, *_ = np.linalg.lstsq(M, V, rcond=None)
            ok = np.linalg.norm(M @ C - V, axis=0) < 1e-9
            for i in np.nonzero(ok)[0]:
                sig.setdefault(targets[i], k)
    return sig


if __name__ == "__main__":
    n = int(sys.argv[1])
    sig = sigma_all(n)
    per = [S for S in sig]
    print("n=%d: %d unions of layers lie in the symmetric span; sigma counts %s" % (
        n, len(per), sorted({k: list(sig.values()).count(k) for k in set(sig.values())}.items())))
    if len(sys.argv) > 2:
        mine = pickle.load(open(sys.argv[2], "rb"))
        r08 = pickle.load(open(sys.argv[3], "rb")) if len(sys.argv) > 3 else {}
        tally = {}
        for S in sorted(sig, key=lambda z: (len(z), sorted(z))):
            lo, decs = mine[S]
            if decs is not None:
                allsym = all(is_symmetric(s, n) for d in decs for s in d[0])
                key = ("complete", "chi==sigma" if lo == sig[S] else "chi=%d sigma=%d" % (lo, sig[S]),
                       "allsym" if allsym else "nonsym")
            else:
                d8 = r08.get((n, S), {})
                key = ("open", "lo=%d" % lo, "sigma=%d" % sig[S],
                       "route08 hi=%s" % d8.get("hi"))
            tally[key] = tally.get(key, 0) + 1
        for k, v in sorted(tally.items()):
            print("  ", k, v)
