"""Rank-5 decompositions of cat_7 with all terms in the vocabulary V (1088 states). For each cheap class
representative (Q,eps): killed set K, surviving set S with projected rays R. Cases: k=1 (4 rays of R
spanning A', residual a K-state) and k=2 (3 rays spanning A', residual in the span of two K-states).
Run from stabrank/: uv run python ../attacks/round10-nonpauli/cat7_rank5_V.py"""
import sys, os, pickle, itertools, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, clifford_to_Zlast, slices, canon
prep=pickle.load(open(SC+'cat7_prep.pkl','rb')); A6=prep['A']
sym=pickle.load(open(SC+'cat7_sym.pkl','rb')); ranks=pickle.load(open(SC+'cat7_exact_final.pkl','rb'))
V=pickle.load(open(SC+'cat7_vocab_V.pkl','rb'))['V']
# global sanity: is A in span(V)?
M=np.linalg.matrix_rank(V,tol=1e-8); Ma=np.linalg.matrix_rank(np.vstack([V,A6]),tol=1e-8)
print(f"|V|={len(V)}, rank(V)={M}, A in span(V): {Ma==M}",flush=True)
def orth(rows):
    Q,_=np.linalg.qr(np.array(rows).T); return Q
def in_span(Q,v): return abs(np.linalg.norm(Q.conj().T@v)**2-np.linalg.norm(v)**2)<1e-7*np.linalg.norm(v)**2
found=[]
for rep,rk in ranks.items():
    if rk is None: continue
    info=sym[rep]; eps,nm,b=info['eps'],info['nm'],info['beta']; Up,sg=clifford_to_Zlast(nm)
    Ap,Bp,beta=slices(A6,6,Up,eps,sg)
    K=[]; rays={}; pre={}
    for i,v in enumerate(V):
        a,bb,_=slices(v,6,Up,eps,sg)
        if np.linalg.norm(a)<1e-9: K.append(i); continue
        key=canon(a); 
        if key not in rays: rays[key]=a/np.linalg.norm(a); pre[key]=[]
        pre[key].append(i)
    keys=list(rays); R=np.array([rays[k] for k in keys]); nR=len(R); t0=time.time()
    Apn=Ap/np.linalg.norm(Ap)
    # ---- triples and quadruples of rays spanning A' (with A' not in a smaller sub-span of them) ----
    triples=[]; quads=[]
    for a in range(nR):
        for bq in range(a+1,nR):
            Q2=orth([R[a],R[bq]])
            if Q2.shape[1]<2 or in_span(Q2,Apn): continue
            P=np.eye(32)-Q2@Q2.conj().T                 # complement of span(a,b)
            App=P@Apn; Rp=(P@R.T).T                     # projected A' and rays
            nrm=np.linalg.norm(Rp,axis=1); ok=nrm>1e-7
            # triples: A'' proportional to c''
            Rn=np.zeros_like(Rp); Rn[ok]=Rp[ok]/nrm[ok][:,None]
            ov=np.abs(Rn.conj()@App)**2/np.linalg.norm(App)**2
            for c in np.flatnonzero((ov>1-1e-7)&ok):
                if c>bq: triples.append((a,bq,c))
            # quadruples: A'' in span(c'',d''): d'' in span(c'', A'') with u = orth(A'' wrt c'')
            U=App[None,:]-(Rn.conj()@App)[:,None]*Rn; un=np.linalg.norm(U,axis=1); oku=(un>1e-7)&ok; U[oku]/=un[oku][:,None]
            G=np.abs(Rn@Rp.conj().T)**2+np.abs(U@Rp.conj().T)**2      # (c,d): |<c,d''>|^2+|<u_c,d''>|^2
            hit=(np.abs(G-nrm[None,:]**2)<1e-7*np.maximum(nrm[None,:]**2,1e-12))&oku[:,None]&ok[None,:]
            for c,d in zip(*np.nonzero(hit)):
                if bq<c<d: quads.append((a,bq,c,d))
    print(f"{rep} (rank {rk}): |K|={len(K)}, rays {nR}; ray triples spanning A': {len(triples)}, quadruples: {len(quads)}  ({time.time()-t0:.0f}s)",flush=True)
    # ---- assemble: choose preimages, coefficients from the projection, residual against K ----
    Kv=V[K]; t0=time.time(); nchk=0
    for tup in [('q',q) for q in quads]+[('t',t) for t in triples]:
        kind,idx=tup; rk_keys=[keys[i] for i in idx]
        for choice in itertools.product(*[pre[k] for k in rk_keys]):
            terms=V[list(choice)]
            Mt=np.stack([slices(v,6,Up,eps,sg)[0] for v in terms],1)
            c=np.linalg.lstsq(Mt,Ap,rcond=None)[0]
            if np.linalg.norm(Mt@c-Ap)>1e-8 or np.any(np.abs(c)<1e-9): continue
            Rres=A6-terms.T@c; nchk+=1
            if np.linalg.norm(Rres)<1e-8: found.append((rep,choice,None)); print("  RANK<=4?!",rep,choice,flush=True); continue
            if kind=='q':
                ov=np.abs(Kv.conj()@Rres)**2/np.linalg.norm(Rres)**2
                for s1 in np.flatnonzero(ov>1-1e-7): found.append((rep,choice,(K[s1],))); print(f"  HIT k=1 {rep} terms {choice} killed {K[s1]}",flush=True)
            else:
                # residual in the span of two K-states: s' in span(s, Rres)
                for si in range(len(K)):
                    Q2=orth([Kv[si],Rres])
                    if Q2.shape[1]<2: continue
                    pr=np.linalg.norm(Kv@Q2.conj(),axis=1)**2
                    for sj in np.flatnonzero(pr>1-1e-7):
                        if sj>si: found.append((rep,choice,(K[si],K[sj]))); print(f"  HIT k=2 {rep} terms {choice} killed {(K[si],K[sj])}",flush=True)
    print(f"  assembled {nchk} candidate systems, hits so far {len(found)}  ({time.time()-t0:.0f}s)",flush=True)
pickle.dump(found,open(SC+'cat7_rank5_V.pkl','wb'))
verified=0
for rep,choice,killed in found:
    terms=list(choice)+(list(killed) if killed else []); Mt=V[terms].T; c,_,rkk,_=np.linalg.lstsq(Mt,A6,rcond=None)
    if np.linalg.norm(Mt@c-A6)<1e-7: verified+=1
print(f"rank-5 decompositions of cat_7 found: {len(found)}, verified: {verified}",flush=True)
