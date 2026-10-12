#!/usr/bin/env python3
"""Round 29 route 03: the rays of one sign chain written in the basis of pieces.
Rebuilds trial `trial` of `r28_02_chain.py L trials seed Mcap maxflats m same|free bias`
(same rng stream), prints every piece (label, per-level support and phase string), every
stabilizer ray of V (restricted support enumeration) with its exact coordinates in the pieces,
and e_min(V, x) for the target and the virtual protrusions w_k.
Usage: python3 scripts/r29_03_rays.py L seed trial m same|free bias [maxflats] [Mcap]
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r28_02_chain import build_chain
from r26_04_amax import atoms_of, smith_exponents, gmul, val_of, GQ, pick_pivot_rows, gq_inverse
import r28_02_exact_support as es

L, seed, trial, m = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
same = sys.argv[5] == "same"
bias = float(sys.argv[6])
maxflats = int(sys.argv[7]) if len(sys.argv) > 7 else 3
Mcap = int(sys.argv[8]) if len(sys.argv) > 8 else 10 ** 9
rng = random.Random(seed)
for tr in range(trial + 1):
    ch = build_chain(L, rng, m=m, maxflats=maxflats, same_T=same, bias=bias)
states, coeffs, n = ch["states"], ch["coeffs"], ch["n"]
M = len(states)
print("structure", ch["info"], "M", M, "n", n)
PH = "1i-j"  # phase codes 0..3 -> 1, i, -1, -i


def lv_desc(s):
    out = {}
    for x in range(1 << n):
        if s[x] >= 0:
            out.setdefault(x >> m, []).append((x & ((1 << m) - 1), PH[int(s[x])]))
    return out


labels = []
cnt = {}
for l, s in enumerate(states):
    d = lv_desc(s)
    ks = sorted(d)
    if len(ks) == 2:
        tag = "B%d" % ks[0]
    elif l + 1 < M and ks == [0] and np.all((states[l + 1] >= 0) == (s >= 0)) and coeffs[l] == coeffs[l + 1] and np.all(states[l + 1][s >= 0] == 0):
        tag = "q0"
    elif l > 0 and labels[l - 1].startswith("q0"):
        tag = "u0"
    else:
        tag = "q%d" % ks[0]
    cnt[tag] = cnt.get(tag, 0) + 1
    labels.append("%s.%d" % (tag, cnt[tag]))
    print("piece %-6s c=%-8g" % (labels[-1], coeffs[l]),
          " | ".join("L%d %s:%s" % (k, [p for p, _ in d[k]], "".join(c for _, c in d[k])) for k in ks))
atom, sig = atoms_of(states)
atom = np.array(atom)
K = len(sig)
N = [[val_of(sg[l]) for l in range(M)] for sg in sig]
piv = pick_pivot_rows(N)
Ninv = gq_inverse([N[a] for a in piv])
cap = {}
orig = es.smith_exponents
es.smith_exponents = lambda cols: (cap.setdefault("s", cols), orig(cols))[1]
res = es.sigma_amax_support(states, restrict=True)
es.smith_exponents = orig
print({k: v for k, v in res.items()})


def fmt(z):
    def f(q):
        return str(q.numerator) if q.denominator == 1 else "%d/%d" % (q.numerator, q.denominator)
    if z.im == 0:
        return f(z.re)
    if z.re == 0:
        return f(z.im) + "i"
    return "(%s+%si)" % (f(z.re), f(z.im))


for col in cap["s"]:
    rhs = [GQ(*col[a]) for a in piv]
    x = [sum((Ninv[i][j] * rhs[j] for j in range(M)), GQ(0)) for i in range(M)]
    nz = [(labels[i], fmt(x[i])) for i in range(M) if not x[i].iszero()]
    pts = [p for p in range(1 << n) if col[atom[p]] != (0, 0)]
    if len(nz) == 1:
        continue
    lv = {}
    for p in pts:
        z = col[atom[p]]
        lv.setdefault(p >> m, []).append((p & ((1 << m) - 1), "1i-j"[[(1, 0), (0, 1), (-1, 0), (0, -1)].index(z)]))
    print("RAY |supp|=%d" % len(pts), " | ".join("L%d %s:%s" % (k, [q for q, _ in lv[k]], "".join(c for _, c in lv[k])) for k in sorted(lv)))
    print("    = " + " + ".join("%s*%s" % (c, lab) for lab, c in nz))

rays = cap["s"]
base = sum(smith_exponents(rays))


def lattice_depth(vec):
    """smallest a with varpi^a vec in L_S(V); vec: dict point -> (re, im)."""
    xa = [(0, 0)] * K
    for p, z in vec.items():
        xa[atom[p]] = z
    for a in range(0, 14):
        if sum(smith_exponents(rays + [xa])) == base:
            return a
        xa = [gmul((1, 1), z) for z in xa]
    return None


# level targets t_k = eps_k 1_{Z_k x k} (level-k part of the B^k pieces; t_L from the coefficients)
vals = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}
for k in range(L + 1):
    tk, wk = {}, {}
    for l, s in enumerate(states):
        if labels[l].startswith("B%d" % k):
            for p in range(1 << n):
                if s[p] >= 0 and p >> m == k:
                    tk[p] = vals[int(s[p])]
                if s[p] >= 0 and p >> m == k + 1:
                    wk[p] = vals[int(s[p])]
    if k == L:  # Z_L = points of level L where w_{L-1} agrees with the level-L u' piece
        wprev = {}
        for l, s in enumerate(states):
            if labels[l].startswith("B%d" % (L - 1)):
                for p in range(1 << n):
                    if s[p] >= 0 and p >> m == L:
                        wprev[p] = int(s[p])
        for l, s in enumerate(states):
            if labels[l].startswith("q%d" % L):
                for p in range(1 << n):
                    if s[p] >= 0 and wprev.get(p) == int(s[p]):
                        tk[p] = vals[int(s[p])]
        wk = {p: (1, 0) for p in range(0)}
    if tk:
        print("t_%d |supp|=%d e_min=%s ; w_%d |supp|=%d e_min=%s" % (k, len(tk), lattice_depth(tk), k, len(wk), lattice_depth(wk)))
