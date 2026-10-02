# 3-qubit exact machinery via projection to 2 qubits: rank <=3 decision and all 3-dim stabilizer-spanned subspaces containing a 3-qubit vector.
import numpy as np, itertools
from rank4lib import *
names3q=[''.join(t) for t in itertools.product('IXYZ',repeat=3)][1:]
U3Z={nm:clifford_to_Zlast(nm) for nm in names3q}
LB2={}
def lb2(t):
    k=canon(t)
    if k not in LB2: LB2[k]=lag_basis(t,2,D2)
    return LB2[k]
def fib2(t):
    o=[np.zeros(4,dtype=complex)]
    for lam in (1,1j,-1,-1j):
        for u in lb2(t): o.append(lam*u)
    return o
def W3_3q(A):
    """A: 3-qubit vector. returns (rank, Ws) with rank in {1,2,3,None}; Ws = dict key->rayset (indices into S3) of 3-dim stabilizer-spanned subspaces containing A (only when rank==3)."""
    An=A/np.linalg.norm(A)
    if canon(An) in D3: return 1,{}
    if spanning_pairs_general(A,S3): return 2,{}
    Ws={}
    def rec(vecs):
        Qb,_=np.linalg.qr(np.stack(vecs,1))
        if abs(np.linalg.norm(Qb.conj().T@An)-1)>1e-7: return
        P=np.round(Qb@Qb.conj().T,5); key=((P.real+0.0)+1j*(P.imag+0.0)).tobytes()
        if key in Ws: return
        proj=np.linalg.norm(S3@Qb.conj(),axis=1)**2; Ws[key]=frozenset(np.flatnonzero(proj>1-1e-7).tolist())
    for nm in names3q:
        U,sigma=U3Z[nm]
        for eps in (1,-1):
            Ap,Bp,beta=slices(A,3,U,eps,sigma)
            if np.linalg.norm(Ap)<1e-9: continue
            Apn=Ap/np.linalg.norm(Ap); k1=canon(Apn)
            if k1 in D2:
                t=S2[D2[k1]]; d=t.conj()@Ap
                for f in fib2(t):
                    R=Bp-d*f
                    if np.linalg.norm(R)<1e-8: continue
                    for a,b in spanning_pairs_general(R,S2):
                        rec([unslice(t,f,3,U,beta),unslice(np.zeros(4),S2[a],3,U,beta),unslice(np.zeros(4),S2[b],3,U,beta)])
            for (ia,ib) in spanning_pairs_general(Ap,S2):
                ta,tb=S2[ia],S2[ib]; d=np.linalg.lstsq(np.stack([ta,tb],1),Ap,rcond=None)[0]
                for fa in fib2(ta):
                    base=Bp-d[0]*fa
                    for fb in fib2(tb):
                        R=base-d[1]*fb
                        if np.linalg.norm(R)<1e-8: continue
                        s1=D2.get(canon(R))
                        if s1 is not None: rec([unslice(ta,fa,3,U,beta),unslice(tb,fb,3,U,beta),unslice(np.zeros(4),S2[s1],3,U,beta)])
    return (3 if Ws else None),Ws
if __name__=='__main__':
    import time
    T3=kron(T,T,T)
    t0=time.time(); r,Ws=W3_3q(T3); print("T3: rank",r,"#3-dim W's",len(Ws),"rays per W",sorted(len(w) for w in Ws.values()),f"{time.time()-t0:.2f}s")
    # cross-check against the 16 known decompositions of T^3
    d3=[frozenset(int(x) for x in t) for t in np.load(SC+'d3.npy')]
    covered=sum(1 for d in d3 if any(d<=w for w in Ws.values()))
    print("known T3 decompositions covered by found W's:",covered,"of",len(d3))
