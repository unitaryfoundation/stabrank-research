# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy", "sympy"]
# ///
"""6-term census of F_3: shard s of S over C(64,6) supports."""
import sys, numpy as np
from itertools import product, combinations
s_id, S_tot = int(sys.argv[1]), int(sys.argv[2])
P3 = list(product([0,1],repeat=3))
T3 = [(d, g) for d in product([0,1],repeat=3) for g in product([0,1],repeat=3)]
def t3fun(d, g, z):
    return (1j)**(d[0]*z[0]+d[1]*z[1]+d[2]*z[2]) * \
           (-1.0)**(g[0]*z[0]*z[1]+g[1]*z[0]*z[2]+g[2]*z[1]*z[2])
A = np.array([[t3fun(d,g,z) for (d,g) in T3] for z in P3])
b = np.array([np.exp(1j*np.pi*sum(z)/4) for z in P3])
cands = []
for i, S in enumerate(combinations(range(64), 6)):
    if i % S_tot != s_id: continue
    M = A[:, S]
    c, *_ = np.linalg.lstsq(M, b, rcond=None)
    if np.linalg.norm(M @ c - b) < 1e-7:
        cands.append(S)
print(f"shard {s_id}: {len(cands)} numeric candidates")
import sympy as sp
I8 = sp.exp(sp.pi*sp.I/4)
def t3sym(d, g, z):
    return sp.I**(d[0]*z[0]+d[1]*z[1]+d[2]*z[2]) * \
           (-1)**(g[0]*z[0]*z[1]+g[1]*z[0]*z[2]+g[2]*z[1]*z[2])
bs = sp.Matrix([I8**sum(z) for z in P3])
good = []
for S in cands:
    M = sp.Matrix([[t3sym(*T3[j], z) for j in S] for z in P3])
    sol = sp.linsolve((M, bs))
    if sol == sp.EmptySet: continue
    v = list(sol)[0]
    if any((not c.free_symbols) and sp.simplify(c) == 0 for c in v): continue
    good.append(S)
print(f"shard {s_id}: {len(good)} exact all-nonzero")
for S in good:
    print("SUP", S)
