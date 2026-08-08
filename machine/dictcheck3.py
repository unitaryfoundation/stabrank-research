# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""n=3: does the FULL Z_4-linear dictionary (512 terms) admit a
3-term decomposition of F_3? Registry says frank_3(F_3) = 4."""
import numpy as np
from itertools import product, combinations
n = 3
P = list(product([0,1],repeat=n))
E = [(a,b) for a in range(n) for b in range(a+1,n)]
terms = [(a,q) for a in product(range(4),repeat=n)
         for q in product([0,1],repeat=len(E))]
def val(t,z):
    a,q = t
    return (1j)**sum(a[v]*z[v] for v in range(n)) * \
           (-1.0)**sum(q[e]*z[x]*z[y] for e,(x,y) in enumerate(E))
T = np.array([[val(t,z) for z in P] for t in terms])       # 512 x 8
F = np.array([np.exp(1j*np.pi*sum(z)/4) for z in P])
N = len(terms)
found = []
for i in range(N):
    ti = T[i]
    ni = ti/np.linalg.norm(ti)
    # project out t_i
    T1 = T - np.outer(T @ ni.conj(), ni)
    F1 = F - (F @ ni.conj())*ni
    for j in range(i+1, N):
        tj = T1[j]
        nj_norm = np.linalg.norm(tj)
        if nj_norm < 1e-12: continue
        nj = tj/nj_norm
        S = T1 - np.outer(T1 @ nj.conj(), nj)              # 512 x 8
        r = F1 - (F1 @ nj.conj())*nj
        rn = np.linalg.norm(r)
        if rn < 1e-9:
            found.append((i,j)); break
        sn = np.linalg.norm(S, axis=1)
        ip = np.abs(S.conj() @ r)
        par = (sn > 1e-9) & (np.abs(ip - sn*rn) < 1e-7*np.maximum(sn*rn,1))
        ks = np.nonzero(par)[0]
        ks = ks[ks > j]
        if len(ks):
            found.append((i,j,int(ks[0]))); break
    if found: break
if found:
    print("3-TERM DECOMPOSITION EXISTS in full dictionary:", found[0])
    S = found[0]
    M = T[list(S)].T
    c, *_ = np.linalg.lstsq(M, F, rcond=None)
    print("residual", np.linalg.norm(M@c - F), "coeffs", np.round(c,4))
    print("terms:", [terms[k] for k in S])
else:
    print("NO 3-term decomposition in the full 512-term dictionary")
    print("=> frank_3(F_3) >= 4 holds for the FULL dictionary too")
