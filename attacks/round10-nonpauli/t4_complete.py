# Complete enumeration of 4-dim stabilizer-spanned subspaces W containing T^4 (hence all optimal decompositions).
import numpy as np, itertools, time, pickle, collections
exec(open('t4_step1.py').read().split('# sign table')[0])
reps,results,sgn=pickle.load(open(SC+'t4_step1.pkl','rb'))
def spanning_pairs(A,E):
    Sub=S4[E]; Sc=Sub.conj()
    u2s=A[None,:]-(Sc@A)[:,None]*Sub; nn=np.linalg.norm(u2s,axis=1); ok=nn>1e-9; u2s[ok]/=nn[ok][:,None]
    ov=np.abs(Sub@Sc.T)**2+np.abs(u2s@Sc.T)**2
    aa,bb=np.nonzero((ov>1-1e-7)&ok[:,None])
    out=set()
    for a,b in zip(aa,bb):
        if a<b and abs(Sub[a].conj()@Sub[b])<1-1e-7: out.add((E[a],E[b]))
    return sorted(out)
def spanning_triples(A,E):
    Sub=S4[E]; Sc=Sub.conj(); M=len(E); out=set()
    for a in range(M):
        u1=Sub[a]; U2=Sub-np.outer(Sub@u1.conj(),u1); n2=np.linalg.norm(U2,axis=1); ok=n2>1e-7; U2[ok]/=n2[ok][:,None]
        t=A-(u1.conj()@A)*u1; U3=t[None,:]-(U2.conj()@t)[:,None]*U2; n3=np.linalg.norm(U3,axis=1); ok3=n3>1e-7; U3[ok3]/=n3[ok3][:,None]
        ov1=np.abs(Sc@u1)**2; ov2=np.abs(U2@Sc.T)**2; ov3=np.abs(U3@Sc.T)**2
        resid=1-ov1[None,:]-ov2-ov3; indep=(1-ov1[None,:]-ov2)>1e-6
        bb,cc=np.nonzero((resid<1e-7)&indep&ok[:,None]&ok3[:,None])
        for b,c in zip(bb,cc):
            if a<b<c: out.add((E[a],E[b],E[c]))
    return sorted(out)
def coeffs(A,idx):
    M=np.stack([S4[j] for j in idx],1); d=np.linalg.lstsq(M,A,rcond=None)[0]; return d
def members(space_basis,E):
    """indices in E of stabilizer states lying in span(space_basis) (basis: rows, need not be orthonormal)"""
    Qb,_=np.linalg.qr(np.stack(space_basis,1)); Sub=S4[E]
    proj=np.linalg.norm(Sub@Qb.conj(),axis=1)**2
    return [E[i] for i in np.flatnonzero(proj>1-1e-7)]
Ws={}   # key -> (rays frozenset)
def Wkey(vecs):
    Qb,_=np.linalg.qr(np.stack(vecs,1)); P=Qb@Qb.conj().T; P=np.round(P,5); P=(P.real+0.0)+1j*(P.imag+0.0); return P.tobytes()
def record(vecs):
    Qb,_=np.linalg.qr(np.stack(vecs,1))
    if abs(np.linalg.norm(Qb.conj().T@T4)-1)>1e-7: return
    key=Wkey(vecs)
    if key in Ws: return
    proj=np.linalg.norm(S4@Qb.conj(),axis=1)**2
    Ws[key]=frozenset(np.flatnonzero(proj>1-1e-7).tolist())
t00=time.time()
for (nm,eps),osz in reps:
    t0=time.time(); Q=Pm[nm]
    E=np.flatnonzero(sgn[nm]==eps); Em=np.flatnonzero(sgn[nm]==-eps)
    A=0.5*(T4+eps*Q@T4); B=T4-A
    Pall=0.5*(S4+eps*(Q@S4.T).T); nrm=np.linalg.norm(Pall,axis=1)
    fib=collections.defaultdict(list)
    for i in range(N):
        if nrm[i]<1e-9: continue
        t=D4[canon(Pall[i])]; fib[t].append((i,S4[t].conj()@Pall[i]))
    Pm_all=S4-Pall     # -eps components
    nW0=len(Ws)
    # ---- k=1: W_A 3-dim
    trip=[tr for tr in spanning_triples(A,E) if np.all(np.abs(coeffs(A,tr))>1e-7)]
    for tr in trip:
        d=coeffs(A,tr); fibs=[fib[t] for t in tr]
        for (i0,m0),(i1,m1) in itertools.product(fibs[0],fibs[1]):
            base=T4-(d[0]/m0)*S4[i0]-(d[1]/m1)*S4[i1]
            idx2=np.array([f[0] for f in fibs[2]]); mu2=np.array([f[1] for f in fibs[2]])
            Rs=base[None,:]-(d[2]/mu2)[:,None]*S4[idx2]
            for q in range(len(Rs)):
                if np.linalg.norm(Rs[q])<1e-8: continue
                s1=D4.get(canon(Rs[q]))
                if s1 is not None: record([S4[i0],S4[i1],S4[idx2[q]],S4[s1]])
    # ---- k=2: W_A 2-dim
    pairs=[pr for pr in spanning_pairs(A,E) if np.all(np.abs(coeffs(A,pr))>1e-7)]
    for pr in pairs:
        d=coeffs(A,pr); X=[x for x in members([S4[pr[0]],S4[pr[1]]],E) if x not in pr]
        for (i0,m0),(i1,m1) in itertools.product(fib[pr[0]],fib[pr[1]]):
            R=T4-(d[0]/m0)*S4[i0]-(d[1]/m1)*S4[i1]
            if np.linalg.norm(R)<1e-8: continue
            # (i) two stabilizer rays in W_- spanning R
            Sub=S4[Em]; Sc=Sub.conj()
            u2s=R[None,:]-(Sc@R)[:,None]*Sub; nn=np.linalg.norm(u2s,axis=1); ok=nn>1e-9; u2s[ok]/=nn[ok][:,None]
            ov=np.abs(Sub@Sc.T)**2+np.abs(u2s@Sc.T)**2
            aa,bb=np.nonzero((ov>1-1e-7)&ok[:,None])
            for a,b in zip(aa,bb):
                if a<b and abs(Sub[a].conj()@Sub[b])<1-1e-7: record([S4[i0],S4[i1],Sub[a],Sub[b]])
            # (ii) one stabilizer ray + a dependent mixed ray over t4 in span(t_a,t_b)
            fa=Pm_all[i0]/m0; fb=Pm_all[i1]/m1          # f(t_a), f(t_b)
            for t4 in X:
                ab=np.linalg.lstsq(np.stack([S4[pr[0]],S4[pr[1]]],1),S4[t4],rcond=None)[0]
                f4=ab[0]*fa+ab[1]*fb
                for (i4,m4) in fib[t4]:
                    d4=Pm_all[i4]/m4-f4
                    Qb,_=np.linalg.qr(np.stack([R,d4],1))
                    if np.linalg.matrix_rank(np.stack([R,d4],1),tol=1e-8)<2: continue
                    proj=np.linalg.norm(S4[Em]@Qb.conj(),axis=1)**2
                    for s1 in np.flatnonzero(proj>1-1e-7):
                        record([S4[i0],S4[i1],S4[i4],S4[Em[s1]]])
    print(f"Q={nm} eps={eps:+d}: triples {len(trip)}, pairs {len(pairs)}, new W's {len(Ws)-nW0}  ({time.time()-t0:.0f}s)",flush=True)
print("total subspaces W (before symmetry closure):",len(Ws),"  time",time.time()-t00)
pickle.dump(Ws,open(SC+'t4_Ws.pkl','wb'))
