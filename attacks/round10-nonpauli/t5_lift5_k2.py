"""k=2 branch of the rank-5 lift for T^5: over the five classes with a rank-3 projected target,
each of the 50 three-dim subspaces, pruned fibre choices, residual of stabilizer rank exactly 2.
Run from stabrank/: uv run python ../attacks/round10-nonpauli/t5_lift5_k2.py"""
import sys, os, pickle, time, itertools
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from rank4lib import SC, S4, S3, D3, D4, T, kron, lag_basis, unslice, clifford_to_Zlast
from stabrank import pauli_filter as pf
from stabrank.stabrank_core import StabilizerDictionary, lift_two_kills
T5=kron(T,T,T,T,T)
out1=pickle.load(open(SC+'t5_step1.pkl','rb'))
tbl=np.load(os.path.join(HERE,'tables','forbidden_T5_rank5.npy'))
dict4=StabilizerDictionary(np.ascontiguousarray(S4)); dict3=StabilizerDictionary(np.ascontiguousarray(S3))
# projectors on 4 qubits: for every signed Pauli (Q',eps'), U' with U'Q'U'^dag = sigma Z_4 and beta'
names4=[''.join(t) for t in itertools.product('IXYZ',repeat=4)][1:]
Us=[]; betas=[]
for nm in names4:
    U,sigma=clifford_to_Zlast(nm)
    for eps in (1,-1): Us.append(U); betas.append(0 if eps*sigma==1 else 1)
Us=np.ascontiguousarray(np.array(Us)); print("projectors:",Us.shape,flush=True)
# 3-qubit fibres: for each t in S3, [0] + lam*u for u in basis(L_t), lam in 4 phases  -> (1080,33,8)
fib3=np.zeros((len(S3),33,8),dtype=complex)
for i,t in enumerate(S3):
    k=1
    for lam in (1,1j,-1,-1j):
        for u in lag_basis(t,3,D3): fib3[i,k]=lam*u; k+=1
fib3=np.ascontiguousarray(fib3)
def witnesses(R):
    return [(a,b) for _,a,b in lift_two_kills(np.ascontiguousarray(R),np.zeros(0,dtype=complex),[],dict4,Us,betas,dict3,np.ascontiguousarray(S3),fib3)]
# ---- self test: planted rank-2 residuals ----
rng=np.random.default_rng(0); ok=0; t0=time.time()
for _ in range(40):
    i,j=rng.choice(len(S4),2,replace=False)
    if abs(S4[i].conj()@S4[j])>1-1e-9: continue
    R=(0.7+0.3j)*S4[i]+(0.4-0.9j)*S4[j]
    w=witnesses(R); ok+=((min(i,j),max(i,j)) in w)
Rr=rng.normal(size=16)+1j*rng.normal(size=16)
print(f"self-test: {ok}/40 planted pairs recovered; random vector witnesses: {len(witnesses(Rr))}; {(time.time()-t0)/41*1e3:.1f} ms per rank-2 test",flush=True)
# ---- the k=2 branch ----
LB={}
def fibre(i):
    if i not in LB:
        o=[np.zeros(16,dtype=complex)]
        for lam in (1,1j,-1,-1j):
            for u in lag_basis(S4[i],4,D4): o.append(lam*u)
        LB[i]=np.array(o)
    return LB[i]
found=[]
for key,v in out1.items():
    if not v['W3']: continue
    A,B,U,beta=v['A'],v['B'],v['U'],v['beta']; t0=time.time(); nres=0; nres_raw=0
    for wk,rays in v['W3'].items():
        rays=sorted(rays); M=np.stack([S4[j] for j in rays],1); d=np.linalg.lstsq(M,A,rcond=None)[0]
        assert np.linalg.norm(M@d-A)<1e-8 and np.all(np.abs(d)>1e-7) and len(rays)==3
        fibs=[]
        for j in rays:
            F=fibre(j); okm=np.array([pf.is_allowed(unslice(S4[j],f_,5,U,beta),5,2,tbl) for f_ in F]); fibs.append(np.ascontiguousarray(F[okm]))
        nres_raw+=65**3; nres+=int(np.prod([len(F) for F in fibs]))
        hits=lift_two_kills(np.ascontiguousarray(B),np.ascontiguousarray(d),fibs,dict4,Us,betas,dict3,np.ascontiguousarray(S3),fib3)
        for idx,i1,i2 in hits:
            terms=[unslice(S4[j],fibs[q][idx[q]],5,U,beta) for q,j in enumerate(rays)]+[unslice(np.zeros(16),S4[i1],5,U,beta),unslice(np.zeros(16),S4[i2],5,U,beta)]
            Mt=np.stack(terms,1); c,_,rk,_=np.linalg.lstsq(Mt,T5,rcond=None)
            verified=rk==5 and np.linalg.norm(Mt@c-T5)<1e-7
            allowed=all(pf.is_allowed(t_,5,2,tbl) for t_ in terms[-2:])
            found.append((key,rays,idx,i1,i2,verified,allowed))
            print(f"  HIT {key} rays {rays} fibres {idx} killed ({i1},{i2}): verified={verified} killed rays allowed={allowed}",flush=True)
    print(f"{key}: {len(v['W3'])} subspaces, residuals {nres} of {nres_raw} raw ({nres/nres_raw:.2e}), hits {sum(1 for h in found if h[0]==key)}  ({time.time()-t0:.0f}s)",flush=True)
pickle.dump(found,open(SC+'t5_lift5_k2_hits.pkl','wb'))
print("k=2 branch: verified rank-5 decompositions found:",sum(1 for h in found if h[5]),flush=True)
