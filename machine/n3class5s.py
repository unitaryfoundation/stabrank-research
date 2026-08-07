# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "sympy"]
# ///
"""Classify ALL 5-term exact decompositions of F_3 = omega_8^{|z|}.
Numeric residual prefilter over all C(64,4) supports, then exact
sympy confirmation of survivors."""
import numpy as np
from itertools import product, combinations
terms = []
for d in product([0,1],repeat=3):
    for q in product([0,1],repeat=3):     # edges 12,13,23
        terms.append((d,q))
pts = list(product([0,1],repeat=3))
def tval(t, z):
    d, q = t
    e = q[0]*z[0]*z[1] + q[1]*z[0]*z[2] + q[2]*z[1]*z[2]
    return (1j)**(d[0]*z[0]+d[1]*z[1]+d[2]*z[2]) * (-1.0)**e
A = np.array([[tval(t, z) for t in terms] for z in pts])   # 8 x 64
b = np.array([np.exp(1j*np.pi/4*sum(z)) for z in pts])
cands = []
for S in combinations(range(64), 5):
    M = A[:, S]
    c, res, rk, _ = np.linalg.lstsq(M, b, rcond=None)
    r = np.linalg.norm(M @ c - b)
    if r < 1e-7:
        cands.append(S)
print("numeric candidates:", len(cands))
import sympy as sp
I8 = sp.exp(sp.pi*sp.I/4)
def tvale(t, z):
    d, q = t
    e = q[0]*z[0]*z[1] + q[1]*z[0]*z[2] + q[2]*z[1]*z[2]
    return (sp.I)**(d[0]*z[0]+d[1]*z[1]+d[2]*z[2]) * (-1)**e
be = sp.Matrix([I8**sum(z) for z in pts])
exact = []
for S in cands:
    Me = sp.Matrix([[tvale(terms[j], z) for j in S] for z in pts])
    sol = sp.linsolve((Me, be))
    if sol == sp.EmptySet:
        continue
    # does an all-nonzero solution exist? On an affine solution set a
    # coordinate is either identically zero or generically nonzero.
    v = list(sol)[0]
    params = sorted(set().union(*[c.free_symbols for c in v]) if any(
        c.free_symbols for c in v) else set(), key=str)
    allnz = True
    for c in v:
        if not c.free_symbols and sp.simplify(c) == 0:
            allnz = False
            break
    if allnz:
        exact.append(S)
print("exact 5-term decompositions:", len(exact))
symcount = 0
for S in exact:
    ok = all(t[0] in [(0,0,0),(1,1,1)] and t[1] in [(0,0,0),(1,1,1)]
             for t in (terms[j] for j in S))
    symcount += ok
print("fully symmetric supports:", symcount)
for S in exact[:6]:
    print("  ", [terms[j] for j in S])
