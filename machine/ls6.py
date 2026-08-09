"""Local search for a 6-term decomposition of F_4: random restarts,
greedy single-term swaps minimising the least-squares residual."""
import numpy as np, sys
from itertools import product
E4=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]; P4=list(product([0,1],repeat=4))
def val(t,z):
    d=t&15;l=(t>>4)&15;c=(t>>8)&63
    de=sum(((d>>v)&1)*z[v] for v in range(4))
    ex=sum(((l>>v)&1)*z[v] for v in range(4))+sum(((c>>k)&1)*z[a]*z[b] for k,(a,b) in enumerate(E4))
    return (1j)**de*(-1.0)**ex
D=np.array([[val(t,z) for z in P4] for t in range(16384)])
b=np.array([np.exp(1j*np.pi*sum(z)/4) for z in P4])
def resid(S):
    A=D[list(S)].T
    c,*_=np.linalg.lstsq(A,b,rcond=None)
    return float(np.linalg.norm(A@c-b)), c
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
best=1e9
for restart in range(400):
    S=list(rng.choice(16384,6,replace=False))
    r,_=resid(S)
    improved=True
    while improved:
        improved=False
        for pos in range(6):
            # try replacing S[pos] by the best alternative, vectorised
            rest=[S[k] for k in range(6) if k!=pos]
            A5=D[rest].T
            c5,*_=np.linalg.lstsq(A5,b,rcond=None)
            r5=b-A5@c5
            n5=np.linalg.norm(r5)
            if n5<1e-9: S=rest+[S[pos]]; r=0.0; improved=False; break
            # best t maximising |<r5,t>|/|t|
            ip=np.abs(D.conj()@r5)/np.linalg.norm(D,axis=1)
            cand=int(np.argmax(ip))
            if cand in rest: 
                ipx=ip.copy(); ipx[cand]=-1; cand=int(np.argmax(ipx))
            newS=rest+[cand]
            rn,_=resid(newS)
            if rn<r-1e-12:
                S=newS; r=rn; improved=True
    if r<best:
        best=r
        if best<1e-9:
            rr,c=resid(S)
            if np.all(np.abs(c)>1e-9):
                print("6-TERM DECOMPOSITION FOUND:",sorted(S),flush=True)
                print("  residual",rr,"coeffs",np.round(c,6),flush=True)
                break
print("best residual over restarts:",round(best,8))
