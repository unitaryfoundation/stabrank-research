# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy"]
# ///
"""Does frank_3 lower-bound the stabilizer rank chi?

frank_3 minimises over FULL-SUPPORT stabilizer states only, so it minimises
over a SUBSET of the decompositions chi ranges over: chi <= frank_3.  Lower
bounds on frank_3 therefore do not transfer to chi.  Check the gap is real by
computing chi(T^{tensor n}) exactly for n = 1, 2 and comparing to the known
frank_3 = 2, 3.
"""
import numpy as np, itertools
from itertools import combinations

def affine_subspaces(n):
    """All affine subspaces of F_2^n, as lists of points."""
    pts=list(range(1<<n)); out=[]
    for k in range(n+1):
        # all k-dim linear subspaces via all sets of k independent generators
        for gens in combinations(range(1,1<<n),k):
            S={0}
            for g in gens: S |= {s^g for s in S}
            if len(S)!=(1<<k): continue
            for shift in range(1<<n):
                A=frozenset(s^shift for s in S)
                out.append(A)
    return sorted(set(out), key=lambda A:(len(A),sorted(A)))

def stabilizer_states(n):
    """All stabilizer states: uniform on an affine subspace A with a phase
    i^{lin} (-1)^{quad} in the coordinates of A."""
    states=set()
    for A in affine_subspaces(n):
        pts=sorted(A); k=len(pts).bit_length()-1
        # parametrise points of A by F_2^k using a basis
        base=pts[0]; gens=[]
        for p in pts:
            v=p^base
            if v and all((v^g) for g in gens):
                # keep independent generators
                S={0}
                for g in gens: S|={s^g for s in S}
                if v not in S: gens.append(v)
        idx={}
        for c in range(1<<len(gens)):
            p=base
            for j,g in enumerate(gens):
                if (c>>j)&1: p^=g
            idx[c]=p
        kk=len(gens)
        E=[(a,b) for a in range(kk) for b in range(a+1,kk)]
        for d in range(1<<kk):
            for l in range(1<<kk):
                for q in range(1<<len(E)):
                    vec=np.zeros(1<<n,dtype=complex)
                    for c in range(1<<kk):
                        bits=[(c>>t)&1 for t in range(kk)]
                        dz=sum(bits[t] for t in range(kk) if (d>>t)&1)
                        lz=sum(bits[t] for t in range(kk) if (l>>t)&1)%2
                        qz=0
                        for e,(a,b) in enumerate(E):
                            if (q>>e)&1: qz^=bits[a]*bits[b]
                        vec[idx[c]]=(1j)**dz*(-1.0)**((lz+qz)%2)
                    v=vec/np.linalg.norm(vec)
                    # canonical rep up to global phase
                    nz=np.nonzero(np.abs(v)>1e-9)[0][0]
                    v=v/ (v[nz]/abs(v[nz]))
                    states.add(tuple(np.round(v,9)))
    return [np.array(s) for s in states]

w8=np.exp(1j*np.pi/4)
for n in (1,2):
    S=stabilizer_states(n)
    T=np.array([w8**bin(z).count('1') for z in range(1<<n)])
    chi=None
    for k in range(1,7):
        for C in combinations(range(len(S)),k):
            A=np.array([S[j] for j in C]).T
            c,*_=np.linalg.lstsq(A,T,rcond=None)
            if np.linalg.norm(A@c-T)<1e-9: chi=k; break
        if chi: break
    print(f"n={n}: {len(S)} stabilizer states, chi(T^n) = {chi}, "
          f"frank_3(F_{n}) = {[None,2,3,4,6][n]}")
