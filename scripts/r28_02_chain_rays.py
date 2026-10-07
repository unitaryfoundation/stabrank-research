#!/usr/bin/env python3
"""Round 28 route 02: anatomy of one sign chain (rebuilt from its seed and trial index).
Prints every stabilizer ray of V by support size, levels and basis membership, the exact
elementary divisors, and the lattice depth e_min(V, x) of the target and of the virtual
protrusions w_k (smallest a with varpi^a x in L_S(V), via the index of the enlarged lattice).
Usage: python3 scripts/r28_02_chain_rays.py L seed trial m same|free bias [maxflats]
"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r28_02_chain import build_chain
from r26_04_amax import atoms_of, smith_exponents, gmul, I4
import r28_02_exact_support as es

L, seed, trial, m = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
same = sys.argv[5] == "same"
bias = float(sys.argv[6])
maxflats = int(sys.argv[7]) if len(sys.argv) > 7 else 3
rng = random.Random(seed)
for tr in range(trial + 1):
    ch = build_chain(L, rng, m=m, maxflats=maxflats, same_T=same, bias=bias)
states = ch["states"]
n = ch["n"]
print("structure", ch["info"], "M", len(states), "n", n)
atom, sig = atoms_of(states)
atom = np.array(atom)
K = len(sig)
cap = {}
orig = es.smith_exponents
def hook(cols):
    cap.setdefault("s", cols)
    return orig(cols)
es.smith_exponents = hook
res = es.sigma_amax_support(states)
es.smith_exponents = orig
print({k: v for k, v in res.items()})
rays = cap["s"]
for col in rays:
    pts = [x for x in range(1 << n) if col[atom[x]] != (0, 0)]
    levels = sorted({x >> m for x in pts})
    inb = any(all((s[x] >= 0) == (col[atom[x]] != (0, 0)) for x in range(1 << n)) for s in states)
    print("ray |supp|=%3d levels=%s basis=%s" % (len(pts), levels, inb))


def to_atom_col(vec):
    """complex-integer vector on points (dict point -> Gaussian int) -> atom column."""
    col = [(0, 0)] * K
    for x, z in vec.items():
        col[atom[x]] = z
    return col


def lattice_depth(cols, x):
    base = sum(smith_exponents(cols))
    for a in range(0, 12):
        xa = x
        for _ in range(a):
            xa = [gmul((1, 1), z) for z in xa]
        if sum(smith_exponents(cols + [xa])) == base:
            return a
    return None


# target and virtual protrusions, as integer vectors on points
vals = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}
t = {}
for s, c in zip(states, ch["coeffs"]):
    for x in range(1 << n):
        if s[x] >= 0:
            z = vals[int(s[x])]
            t[x] = (t.get(x, (0, 0))[0] + c * z[0], t.get(x, (0, 0))[1] + c * z[1])
t = {x: (int(round(z[0])), int(round(z[1]))) for x, z in t.items() if abs(z[0]) + abs(z[1]) > 1e-9}
print("target: |supp|=%d  e_min(V,t)=%s" % (len(t), lattice_depth(rays, to_atom_col(t))))
# protrusions: for each level k >= 1, w_{k-1} = eps_k on G_k x {k}: recover from the B pieces (the
# second half of each B piece), i.e. sum over pieces of level-(k) part of B^{k-1}
for k in range(1, L + 1):
    w = {}
    for s, c in zip(states, ch["coeffs"]):
        pts = [x for x in range(1 << n) if s[x] >= 0]
        lv = {x >> m for x in pts}
        if lv == {k - 1, k}:  # a B^{k-1} piece
            for x in pts:
                if x >> m == k:
                    w[x] = vals[int(s[x])]
    if w:
        print("w_%d: |supp|=%d  e_min(V,w)=%s" % (k - 1, len(w), lattice_depth(rays, to_atom_col(w))))
