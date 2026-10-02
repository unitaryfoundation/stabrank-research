"""Vocabulary-restricted search for rank-5 decompositions of the 6-qubit target A of a T^7 class (after t7_class.py
stages A-C with a nonempty vocabulary). Cases up to symmetry: one killed term in a cheap class representative;
(k=1) four survivors with independent projections, residual a killed vocabulary state; (k=2) three survivors and
two killed states; (k=2) four survivors with dependent projections and one killed state.
usage: uv run python t7_rank5_search.py <Pauli> <eps>"""
import sys, os, pickle, itertools, time, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from rank4lib import SC, clifford_to_Zlast, slices, canon
Q7=sys.argv[1]; EPS=int(sys.argv[2]); TAG=f"t7_{Q7}_{'p' if EPS>0 else 'm'}"; OUT=SC+TAG
def log(*a): print(f"[{TAG}]",*a,flush=True)
prep=pickle.load(open(OUT+'/prep.pkl','rb')); A6=prep['A']; ranks=pickle.load(open(OUT+'/ranks.pkl','rb')); voc=pickle.load(open(OUT+'/vocab.pkl','rb'))
groups=voc['groups']
def state_of(group):
    for x0 in range(64):
        v=np.zeros(64,dtype=complex); v[x0]=1
        for (x,z,s) in group:
            if (x,z)==(0,0): continue
            w=np.zeros(64,dtype=complex)
            for y in range(64):
                ph=(1j)**(bin(x&z).count('1'))*((-1)**bin(z&y).count('1')); w[y^x]+=ph*v[y]
            v=(v+s*w)/2
        if np.linalg.norm(v)>1e-9: return v/np.linalg.norm(v)
V=np.array([state_of(g) for g in groups]); log(f"vocabulary {V.shape}")
M=np.linalg.matrix_rank(V,tol=1e-8); Ma=np.linalg.matrix_rank(np.vstack([V,A6]),tol=1e-8); log(f"rank(V)={M}, A in span(V): {Ma==M}")
if Ma!=M: log("A not in span(V): no rank-5 decomposition; chi(A)>=6"); pickle.dump([],open(OUT+'/rank5_hits.pkl','wb')); sys.exit()
def orth(rows):
    Q,_=np.linalg.qr(np.array(rows).T); return Q
def in_span(Q,v): return abs(np.linalg.norm(Q.conj().T@v)**2-np.linalg.norm(v)**2)<1e-7*np.linalg.norm(v)**2
found=[]
for rep,rk in ranks.items():
    if rk is None or rk==0 or (rk!='?' and rk>4): continue
    eps=1 if rep[0]=='+' else -1; nm=rep[1:].replace('_','I'); Up,sg=clifford_to_Zlast(nm); Ap,Bp,beta=slices(A6,6,Up,eps,sg)
    K=[]; rays={}; pre={}
    for i,v in enumerate(V):
        a,bb,_=slices(v,6,Up,eps,sg)
        if np.linalg.norm(a)<1e-9: K.append(i); continue
        key=canon(a)
        if key not in rays: rays[key]=a/np.linalg.norm(a); pre[key]=[]
        pre[key].append(i)
    keys=list(rays); R=np.array([rays[k] for k in keys]); nR=len(R); Apn=Ap/np.linalg.norm(Ap); Kv=V[K]; t0=time.time()
    triples=[]; quads=[]
    for a in range(nR):
        for bq in range(a+1,nR):
            Q2=orth([R[a],R[bq]])
            if Q2.shape[1]<2 or in_span(Q2,Apn): continue
            P=np.eye(32)-Q2@Q2.conj().T; App=P@Apn; Rp=(P@R.T).T; nrm=np.linalg.norm(Rp,axis=1); ok=nrm>1e-7
            Rn=np.zeros_like(Rp); Rn[ok]=Rp[ok]/nrm[ok][:,None]
            ov=np.abs(Rn.conj()@App)**2/np.linalg.norm(App)**2
            for c in np.flatnonzero((ov>1-1e-7)&ok):
                if c>bq: triples.append((a,bq,c))
            U=App[None,:]-(Rn.conj()@App)[:,None]*Rn; un=np.linalg.norm(U,axis=1); oku=(un>1e-7)&ok; U[oku]/=un[oku][:,None]
            G=np.abs(Rn@Rp.conj().T)**2+np.abs(U@Rp.conj().T)**2
            hit=(np.abs(G-nrm[None,:]**2)<1e-7*np.maximum(nrm[None,:]**2,1e-12))&oku[:,None]&ok[None,:]
            for c,d in zip(*np.nonzero(hit)):
                if bq<c<d: quads.append((a,bq,c,d))
    log(f"{rep} (rank {rk}): |K|={len(K)}, rays {nR}, spanning triples {len(triples)}, quadruples {len(quads)} ({time.time()-t0:.0f}s)")
    nsys=0
    # k=1: four independent survivors + one killed state
    for q4 in quads:
        for choice in itertools.product(*[pre[keys[i]] for i in q4]):
            terms=V[list(choice)]; Mt=np.stack([slices(v,6,Up,eps,sg)[0] for v in terms],1)
            c=np.linalg.lstsq(Mt,Ap,rcond=None)[0]
            if np.linalg.norm(Mt@c-Ap)>1e-8 or np.any(np.abs(c)<1e-9): continue
            Rres=A6-terms.T@c; nsys+=1
            if np.linalg.norm(Rres)<1e-8: found.append((rep,choice,None)); log("  rank<=4 ?!"); continue
            ov=np.abs(Kv.conj()@Rres)**2/np.linalg.norm(Rres)**2
            for s1 in np.flatnonzero(ov>1-1e-7): found.append((rep,choice,(K[s1],))); log(f"  HIT k=1 {choice} killed {K[s1]}")
    # k=2 with two killed: three survivors (basis)
    for t3 in triples:
        for choice in itertools.product(*[pre[keys[i]] for i in t3]):
            terms=V[list(choice)]; Mt=np.stack([slices(v,6,Up,eps,sg)[0] for v in terms],1)
            c=np.linalg.lstsq(Mt,Ap,rcond=None)[0]
            if np.linalg.norm(Mt@c-Ap)>1e-8 or np.any(np.abs(c)<1e-9): continue
            Rres=A6-terms.T@c; nsys+=1
            if np.linalg.norm(Rres)<1e-8: continue
            for si in range(len(K)):
                Q2=orth([Kv[si],Rres])
                if Q2.shape[1]<2: continue
                pr=np.linalg.norm(Kv@Q2.conj(),axis=1)**2
                for sj in np.flatnonzero(pr>1-1e-7):
                    if sj>si: found.append((rep,choice,(K[si],K[sj]))); log(f"  HIT k=2 {choice} killed {(K[si],K[sj])}")
    # k=2 with one killed: four survivors with dependent projections (rays in the span of a spanning triple)
    for a,bq,c in triples:
        Q,_=np.linalg.qr(np.stack([R[a],R[bq],R[c]],1))
        X=[x for x in range(nR) if abs(np.linalg.norm(Q.conj().T@R[x])**2-1)<1e-7]
        for x in X:
            for choice in itertools.product(pre[keys[a]],pre[keys[bq]],pre[keys[c]],pre[keys[x]]):
                if len(set(choice))<4: continue
                Sm=V[list(choice)]
                if np.linalg.matrix_rank(Sm.T,tol=1e-8)<4: continue
                Qa,_=np.linalg.qr(np.column_stack([Sm.T,A6])); nsys+=1
                pr=np.linalg.norm(Kv@Qa.conj(),axis=1)**2
                for s1 in np.flatnonzero(pr>1-1e-7):
                    Mt=np.column_stack([Sm.T,V[K[s1]]]); cc,_,rkk,_=np.linalg.lstsq(Mt,A6,rcond=None)
                    if rkk==5 and np.linalg.norm(Mt@cc-A6)<1e-7 and np.all(np.abs(cc)>1e-9): found.append((rep,choice,(K[s1],))); log(f"  HIT k=2' {choice} killed {K[s1]}")
    log(f"  systems checked {nsys}, hits so far {len(found)}  ({time.time()-t0:.0f}s)")
pickle.dump(found,open(OUT+'/rank5_hits.pkl','wb'))
log(f"rank-5 decompositions found: {len(found)} => chi(A) {'= 6 (with the QPG upper bound where applicable)' if not found else '<= 5'}")
