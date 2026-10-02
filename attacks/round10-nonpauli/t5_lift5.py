"""k=1 lift for rank-5 decompositions of T^5 over the classes whose projected target has 4-dim
stabilizer-spanned subspaces. Run from stabrank/: uv run python ../attacks/round10-nonpauli/t5_lift5.py [class ...]"""
import sys, os, glob, pickle, time, itertools
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from rank4lib import SC, S4, D4, T, kron, lag_basis, unslice, canon
from stabrank import pauli_filter as pf
from stabrank.stabrank_core import StabilizerDictionary, lift_one_kill
T5=kron(T,T,T,T,T)
out1=pickle.load(open(SC+'t5_step1.pkl','rb'))
tbl=np.load(os.path.join(HERE,'tables','forbidden_T5_rank5.npy'))
print(f"rank-5 table: {int(tbl.sum())} forbidden signed Paulis",flush=True)
dictionary=StabilizerDictionary(np.ascontiguousarray(S4))
LB={}
def fibre(i):
    if i not in LB:
        o=[np.zeros(16,dtype=complex)]
        for lam in (1,1j,-1,-1j):
            for u in lag_basis(S4[i],4,D4): o.append(lam*u)
        LB[i]=np.array(o)
    return LB[i]
def run_class(key):
    v=out1[key]; A,B,U,beta=v['A'],v['B'],v['U'],v['beta']
    f=SC+f't5_step3_{key[0]}_{key[1]}.pkl'
    if not os.path.exists(f): print(f"{key}: stage 3 not finished",flush=True); return []
    hist,Ws=pickle.load(open(f,'rb'))
    allowed_cache={}
    def allowed_fibre(i):
        if i not in allowed_cache:
            F=fibre(i); ok=[]
            for f_ in F:
                m=unslice(S4[i],f_,5,U,beta)
                ok.append(pf.is_allowed(m,5,2,tbl))
            allowed_cache[i]=np.array(ok)
        return allowed_cache[i]
    t0=time.time(); nb=0; nprod_raw=0; nprod=0; found=[]
    for wk,rays in Ws.items():
        rays=sorted(rays)
        for basis in itertools.combinations(rays,4):
            M=np.stack([S4[j] for j in basis],1)
            if np.linalg.matrix_rank(M,tol=1e-8)<4: continue
            d=np.linalg.lstsq(M,A,rcond=None)[0]
            if np.linalg.norm(M@d-A)>1e-8 or np.any(np.abs(d)<1e-7): continue
            nb+=1
            fibs=[]; 
            for j in basis:
                F=fibre(j); ok=allowed_fibre(j); fibs.append(np.ascontiguousarray(F[ok]))
            nprod_raw+=65**4; nprod+=int(np.prod([len(F) for F in fibs]))
            if any(len(F)==0 for F in fibs): continue
            hits=lift_one_kill(np.ascontiguousarray(B),np.ascontiguousarray(d),fibs,dictionary)
            for idx,s1 in hits:
                terms=[unslice(S4[j],fibs[q][idx[q]],5,U,beta) for q,j in enumerate(basis)]+[unslice(np.zeros(16),S4[s1],5,U,beta)]
                Mt=np.stack(terms,1); c,_,rk,_=np.linalg.lstsq(Mt,T5,rcond=None)
                ok=rk==5 and np.linalg.norm(Mt@c-T5)<1e-7
                found.append((key,basis,idx,s1,ok,pf.is_allowed(terms[-1],5,2,tbl)))
                print(f"  HIT {key} basis {basis} fibres {idx} killed {s1}: verified={ok}, killed ray allowed={found[-1][-1]}",flush=True)
    print(f"{key}: {len(Ws)} subspaces, {nb} bases, fibre product {nprod:.3g} of {nprod_raw:.3g} raw ({nprod/max(nprod_raw,1):.2e}), hits {len(found)}  ({time.time()-t0:.0f}s)",flush=True)
    return found
keys=[k for k in out1 if os.path.exists(SC+f't5_step3_{k[0]}_{k[1]}.pkl') and pickle.load(open(SC+f't5_step3_{k[0]}_{k[1]}.pkl','rb'))[1]]
if len(sys.argv)>1: keys=[k for k in keys if k[0] in sys.argv[1:]]
print("classes with 4-dim subspaces available:",keys,flush=True)
allf=[]
for k in keys: allf+=run_class(k)
pickle.dump(allf,open(SC+'t5_lift5_hits.pkl','wb'))
print("total verified rank-5 decompositions found:",sum(1 for h in allf if h[4]),flush=True)
