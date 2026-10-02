# n=5, stage 3 (complete): for each non-cheap class, all 4-dim stabilizer-spanned subspaces containing A_Q (chi(A_Q)>=4 known).
import numpy as np, itertools, time, pickle, sys, multiprocessing as mp
from rank4lib import *
from rank3lib import W3_3q
names4=[''.join(t) for t in itertools.product('IXYZ',repeat=4)][1:]
U4Z={nm:clifford_to_Zlast(nm) for nm in names4}
LB3c={}
def lb3(i):
    if i not in LB3c: LB3c[i]=lag_basis(S3[i],3,D3)
    return LB3c[i]
def fib3(i):
    o=[np.zeros(8,dtype=complex)]
    for lam in (1,1j,-1,-1j):
        for u in lb3(i): o.append(lam*u)
    return o
def spanning_triples_general(A,S):
    Sc=S.conj(); M=len(S); out=set()
    for a in range(M):
        u1=S[a]; U2=S-np.outer(S@u1.conj(),u1); n2=np.linalg.norm(U2,axis=1); ok=n2>1e-7; U2[ok]/=n2[ok][:,None]
        t=A-(u1.conj()@A)*u1; U3=t[None,:]-(U2.conj()@t)[:,None]*U2; n3=np.linalg.norm(U3,axis=1); ok3=n3>1e-7; U3[ok3]/=n3[ok3][:,None]
        ov1=np.abs(Sc@u1)**2; ov2=np.abs(U2@Sc.T)**2; ov3=np.abs(U3@Sc.T)**2
        resid=np.linalg.norm(A)**2*(1-0)  # placeholder
        An=A/np.linalg.norm(A)
        res=1-ov1[None,:]-ov2-ov3; indep=(1-ov1[None,:]-ov2)>1e-6
        bb,cc=np.nonzero((res<1e-7)&indep&ok[:,None]&ok3[:,None])
        for b,c in zip(bb,cc):
            if a<b<c:
                d=np.linalg.lstsq(np.stack([S[a],S[b],S[c]],1),A,rcond=None)[0]
                if np.all(np.abs(d)>1e-7): out.add((a,b,c))
    return sorted(out)
def members3(vecs):
    Qb,_=np.linalg.qr(np.stack(vecs,1)); proj=np.linalg.norm(S3@Qb.conj(),axis=1)**2
    return np.flatnonzero(proj>1-1e-7).tolist()
def W4_containing(A):
    An=A/np.linalg.norm(A); Ws={}; hist={}
    def rec(vecs):
        Qb,_=np.linalg.qr(np.stack(vecs,1))
        if abs(np.linalg.norm(Qb.conj().T@An)-1)>1e-7: return
        P=np.round(Qb@Qb.conj().T,5); key=((P.real+0.0)+1j*(P.imag+0.0)).tobytes()
        if key in Ws: return
        proj=np.linalg.norm(S4@Qb.conj(),axis=1)**2; Ws[key]=frozenset(np.flatnonzero(proj>1-1e-7).tolist())
    for nm in names4:
        U,sigma=U4Z[nm]
        for eps in (1,-1):
            Ap,Bp,beta=slices(A,4,U,eps,sigma)
            if np.linalg.norm(Ap)<1e-9: hist['zero']=hist.get('zero',0)+1; continue
            r,W3s=W3_3q(Ap); hist[r]=hist.get(r,0)+1
            kill=lambda v: unslice(np.zeros(8),v,4,U,beta)
            mix=lambda t,f: unslice(t,f,4,U,beta)
            if r==3:
                for wk,rays in W3s.items():
                    rays=sorted(rays)
                    for tr in itertools.combinations(rays,3):
                        M=np.stack([S3[j] for j in tr],1)
                        if np.linalg.matrix_rank(M,tol=1e-8)<3: continue
                        d=np.linalg.lstsq(M,Ap,rcond=None)[0]
                        if np.linalg.norm(M@d-Ap)>1e-8 or np.any(np.abs(d)<1e-7): continue
                        o0,o1,o2=[fib3(j) for j in tr]; O2=np.array(o2)
                        for f0 in o0:
                            b0=Bp-d[0]*f0
                            for f1 in o1:
                                Rs=(b0-d[1]*f1)[None,:]-d[2]*O2
                                for q in np.flatnonzero(np.linalg.norm(Rs,axis=1)>1e-8):
                                    s1=D3.get(canon(Rs[q]))
                                    if s1 is not None: rec([mix(S3[tr[0]],f0),mix(S3[tr[1]],f1),mix(S3[tr[2]],o2[q]),kill(S3[s1])])
            if r in (1,2):
                for (ia,ib) in spanning_pairs_general(Ap,S3):
                    ta,tb=S3[ia],S3[ib]; d=np.linalg.lstsq(np.stack([ta,tb],1),Ap,rcond=None)[0]
                    X=[x for x in members3([ta,tb]) if x not in (ia,ib)]
                    Xab={x:np.linalg.lstsq(np.stack([ta,tb],1),S3[x],rcond=None)[0] for x in X}
                    for fa in fib3(ia):
                        base=Bp-d[0]*fa
                        for fb in fib3(ib):
                            R=base-d[1]*fb
                            if np.linalg.norm(R)<1e-8: continue
                            for a,b in spanning_pairs_general(R,S3): rec([mix(ta,fa),mix(tb,fb),kill(S3[a]),kill(S3[b])])
                            for x in X:
                                al,be=Xab[x]; f4b=al*fa+be*fb
                                for f4 in fib3(x):
                                    d4=f4-f4b
                                    if np.linalg.matrix_rank(np.stack([R,d4],1),tol=1e-8)<2: continue
                                    for s in members3([R,d4]): rec([mix(ta,fa),mix(tb,fb),mix(S3[x],f4),kill(S3[s])])
            if r==1:
                it=D3[canon(Ap/np.linalg.norm(Ap))]; t=S3[it]; d=t.conj()@Ap
                for f in fib3(it):
                    R=Bp-d*f
                    if np.linalg.norm(R)<1e-8: continue
                    for a,b,c in spanning_triples_general(R,S3): rec([mix(t,f),kill(S3[a]),kill(S3[b]),kill(S3[c])])
    return hist,Ws
def work(key):
    out=pickle.load(open(SC+'t5_step1.pkl','rb')); v=out[key]
    t0=time.time(); hist,Ws=W4_containing(v['A'])
    pickle.dump((hist,Ws),open(SC+f't5_step3_{key[0]}_{key[1]}.pkl','wb'))
    return key,hist,len(Ws),sorted(set(len(w) for w in Ws.values())),time.time()-t0
if __name__=='__main__':
    out=pickle.load(open(SC+'t5_step1.pkl','rb'))
    todo=[k for k,v in out.items() if not v['W3']]
    print("classes to process:",len(todo),flush=True)
    with mp.get_context('fork').Pool(8) as pool:
        for key,hist,nW,raycounts,dt in pool.imap_unordered(work,todo):
            print(f"Q={key[0]} eps={key[1]:+d}: projected-rank hist {hist}; 4-dim W's: {nW} (rays per W {raycounts})  ({dt:.0f}s)",flush=True)
    print("done",flush=True)
