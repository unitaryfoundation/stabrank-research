# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Profile (symmetrization) lower bound on frank_3.

Any decomposition F_n = sum c_i t_i projects, under averaging over each
Hamming-weight slice, to f_n = sum c_i p_{t_i} in C^{n+1}, where
p_t(w) = mean of t over {|z| = w}.  So frank_3(F_n) >= rho(n), the least
N with f_n in the span of N profiles.  Question: how big can rho(n) get?
"""
import numpy as np, itertools
from itertools import combinations

def dictionary(n):
    """All (d, lin, quad) quadratic phase functions; yields (label, vector)."""
    E = [(a,b) for a in range(n) for b in range(a+1,n)]
    Z = np.arange(1<<n)
    bit = np.array([[(z>>v)&1 for v in range(n)] for z in Z])
    for d in range(1<<n):
        dz = bit[:, [v for v in range(n) if (d>>v)&1]].sum(axis=1) if d else np.zeros(1<<n,int)
        for l in range(1<<n):
            lz = bit[:, [v for v in range(n) if (l>>v)&1]].sum(axis=1) % 2 if l else np.zeros(1<<n,int)
            for q in range(1<<len(E)):
                qz = np.zeros(1<<n,int)
                for e,(a,b) in enumerate(E):
                    if (q>>e)&1: qz ^= bit[:,a]*bit[:,b]
                yield (d,l,q), (1j)**dz * (-1.0)**((lz+qz)%2)

w8 = np.exp(1j*np.pi/4)
for n in (3,4):
    Z = np.arange(1<<n)
    wt = np.array([bin(z).count('1') for z in Z])
    slices = [np.where(wt==w)[0] for w in range(n+1)]
    profs, labels = [], []
    for lbl, v in dictionary(n):
        profs.append(np.array([v[s].mean() for s in slices]))
        labels.append(lbl)
    P = np.array(profs)                                  # |D| x (n+1)
    # dedupe profiles
    U, idx = np.unique(np.round(P,9), axis=0, return_index=True)
    f = np.array([w8**w for w in range(n+1)])
    rho = None
    for k in range(1, n+3):
        for S in combinations(range(len(U)), k):
            A = U[list(S)].T
            c, *_ = np.linalg.lstsq(A, f, rcond=None)
            if np.linalg.norm(A@c - f) < 1e-9 and np.all(np.abs(c) > 1e-9):
                rho = k; break
        if rho: break
    print(f"n={n}: |D|={len(P)}, distinct profiles={len(U)}, "
          f"profile-space dim={np.linalg.matrix_rank(U,tol=1e-9)} (ambient {n+1}), "
          f"rho(n)={rho}   [frank_3 = {[None,2,3,4,6][n] if n<=4 else '?'}]")
