"""(1) Missing case: one killed term + four survivors with dependent projections (k=2, one killed), rank-3 classes.
(2) Cross-checks of the vocabulary V: every V state's signed group (C++) lies in the cheap set; random allowed
states from the C++ sampler with the complementary forbidden table all lie in V."""
import sys, os, pickle, itertools, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, clifford_to_Zlast, slices, canon
from stabrank import pauli_filter as pf
from stabrank.stabrank_core import stabilizer_group_codes, sample_allowed_stabilizer_state
prep=pickle.load(open(SC+'cat7_prep.pkl','rb')); A6=prep['A']
sym=pickle.load(open(SC+'cat7_sym.pkl','rb')); ranks=pickle.load(open(SC+'cat7_exact_final.pkl','rb'))
Vd=pickle.load(open(SC+'cat7_vocab_V.pkl','rb')); V=Vd['V']; groups=Vd['groups']
# ---- (2) cross-checks ----
cheap=set()
for g in groups:
    for (x,z,s) in g:
        if (x,z)!=(0,0): cheap.add((x,z,s))
def to_code(x,z,s):   # Hermitian (x,z,sign) -> Weyl code via pauli_filter (string form)
    st=''.join('IXYZ'[(x>>(5-i)&1)+2*(z>>(5-i)&1) if ((x>>(5-i)&1),(z>>(5-i)&1))!=(1,1) else 2] for i in range(6))
    st=''.join({(0,0):'I',(1,0):'X',(1,1):'Y',(0,1):'Z'}[((x>>(5-i))&1,(z>>(5-i))&1)] for i in range(6))
    return pf.hermitian_pauli_code(st,s)
cheap_codes=set(to_code(*p) for p in cheap)
bad=0
for v in V:
    codes=set(stabilizer_group_codes(np.ascontiguousarray(v),6,2))
    if not codes<=cheap_codes or len(codes)!=63: bad+=1
print(f"V states whose C++ signed group is not inside the cheap set: {bad} of {len(V)}",flush=True)
tbl=np.ones(pf.table_size(6,2),dtype=np.uint8)
for c in cheap_codes: tbl[c]=0        # forbid everything except the cheap set
Vkeys=set(canon(v) for v in V); miss=0; got=0
for seed in range(3000):
    s=sample_allowed_stabilizer_state(6,2,tbl,seed=seed,max_attempts=200000)
    if s.shape[0]==0: continue
    got+=1
    if canon(s) not in Vkeys: miss+=1
print(f"sampler: {got} allowed states drawn, {miss} not in V (must be 0)",flush=True)
# ---- (1) missing case ----
found=[]
for rep,rk in ranks.items():
    if rk!=3: continue
    info=sym[rep]; eps,nm,b=info['eps'],info['nm'],info['beta']; Up,sg=clifford_to_Zlast(nm)
    Ap,Bp,beta=slices(A6,6,Up,eps,sg)
    K=[]; rays={}; pre={}
    for i,v in enumerate(V):
        a,bb,_=slices(v,6,Up,eps,sg)
        if np.linalg.norm(a)<1e-9: K.append(i); continue
        key=canon(a)
        if key not in rays: rays[key]=a/np.linalg.norm(a); pre[key]=[]
        pre[key].append(i)
    keys=list(rays); R=np.array([rays[k] for k in keys]); Kv=V[K]; Apn=Ap/np.linalg.norm(Ap)
    t0=time.time(); ntrip=0; nsys=0
    # spanning triples via the vectorized pair method
    triples=[]
    for a in range(len(R)):
        for bq in range(a+1,len(R)):
            Q2,_=np.linalg.qr(np.stack([R[a],R[bq]],1))
            if abs(np.linalg.norm(Q2.conj().T@Apn)**2-1)<1e-7: continue
            P=np.eye(32)-Q2@Q2.conj().T; App=P@Apn; Rp=(P@R.T).T; nrm=np.linalg.norm(Rp,axis=1); ok=nrm>1e-7
            Rn=np.zeros_like(Rp); Rn[ok]=Rp[ok]/nrm[ok][:,None]
            ov=np.abs(Rn.conj()@App)**2/np.linalg.norm(App)**2
            for c in np.flatnonzero((ov>1-1e-7)&ok):
                if c>bq: triples.append((a,bq,c))
    for a,bq,c in triples:
        Q,_=np.linalg.qr(np.stack([R[a],R[bq],R[c]],1))
        ntrip+=1
        X=[x for x in range(len(R)) if abs(np.linalg.norm(Q.conj().T@R[x])**2-1)<1e-7]   # rays in the 3-dim span (incl. a,b,c)
        for x in X:
            for choice in itertools.product(pre[keys[a]],pre[keys[bq]],pre[keys[c]],pre[keys[x]]):
                if len(set(choice))<4: continue
                S=V[list(choice)]; Qs,_=np.linalg.qr(S.T)
                if np.linalg.matrix_rank(S.T,tol=1e-8)<4: continue
                res=A6-Qs@(Qs.conj().T@A6); nsys+=1
                if np.linalg.norm(res)<1e-8: found.append((rep,choice,None)); print("  rank<=4 ?!",rep,choice,flush=True); continue
                # s1 in span(S, A)  <=>  A in span(S, s1)
                Qa,_=np.linalg.qr(np.column_stack([S.T,A6]))
                pr=np.linalg.norm(Kv@Qa.conj(),axis=1)**2
                for s1 in np.flatnonzero(pr>1-1e-7):
                    Mt=np.column_stack([S.T,V[K[s1]]]); cc,_,rkk,_=np.linalg.lstsq(Mt,A6,rcond=None)
                    if rkk==5 and np.linalg.norm(Mt@cc-A6)<1e-7 and np.all(np.abs(cc)>1e-9):
                        found.append((rep,choice,K[s1])); print(f"  HIT (one killed, dependent survivors) {rep} {choice} killed {K[s1]}",flush=True)
    print(f"{rep}: spanning triples {ntrip}, systems checked {nsys}, hits {sum(1 for f in found if f[0]==rep)}  ({time.time()-t0:.0f}s)",flush=True)
print("missing-case rank-5 decompositions found:",len(found),flush=True)
