import numpy as np, itertools, time, pickle
SC='/private/tmp/claude-501/-Users-farrokhlabib-Documents-github-analytic-rank/a0fdd138-3c5a-4081-8338-86f29236c486/scratchpad/'
S4=np.load(SC+'stab4.npy'); N=len(S4); n=4
w=np.exp(1j*np.pi/4); T=np.array([1,w])/np.sqrt(2)
def kron(*a):
    o=np.array([1+0j])
    for x in a: o=np.kron(o,x)
    return o
T4=kron(T,T,T,T)
def canon(v):
    v=v/np.linalg.norm(v); nz=np.flatnonzero(np.abs(v)>1e-7)[0]; v=v/(v[nz]/abs(v[nz])); v=np.round(v,5); v=(v.real+0.0)+1j*(v.imag+0.0); return v.tobytes()
D4={canon(s):i for i,s in enumerate(S4)}
I=np.eye(2); X=np.array([[0,1],[1,0]]); Y=np.array([[0,-1j],[1j,0]]); Z=np.diag([1.,-1.]); P1=[I,X,Y,Z]
names=[''.join(t) for t in itertools.product('IXYZ',repeat=n)][1:]
Pm={nm:kron(*[P1['IXYZ'.index(c)] for c in nm]).reshape(16,16) if False else None for nm in names}
def pmat(nm):
    M=np.array([[1.+0j]])
    for c in nm: M=np.kron(M,P1['IXYZ'.index(c)])
    return M
Pm={nm:pmat(nm) for nm in names}
# sign table: sgn[nm][i] = +1/-1 if Q s_i = +-s_i else 0
t0=time.time(); sgn={}
for nm in names:
    R=(Pm[nm]@S4.T).T
    s=np.zeros(N,dtype=np.int8)
    s[np.linalg.norm(R-S4,axis=1)<1e-7]=1; s[np.linalg.norm(R+S4,axis=1)<1e-7]=-1
    sgn[nm]=s
print("sign table done",time.time()-t0,"s; states per signed Pauli:",{k:int((sgn[k]==1).sum()) for k in names[:3]})
# symmetry group of T4 acting on signed Paulis: qubit transpositions, C_i = X S^dagger (fixes T up to phase), antiunitary K = S^{(x)4} conj
S=np.diag([1,1j]); C=X@S.conj().T
def conj_by(U,M): return U@M@U.conj().T
def signed_pauli_id(M):
    for nm in names:
        if np.allclose(M,Pm[nm],atol=1e-9): return (nm,1)
        if np.allclose(M,-Pm[nm],atol=1e-9): return (nm,-1)
    raise ValueError
def local(U,i):
    ops=[I]*n; ops[i]=U; return kron(*ops).reshape(16,16) if False else pmat_from(ops)
def pmat_from(ops):
    M=np.array([[1.+0j]])
    for o in ops: M=np.kron(M,o)
    return M
def perm_matrix(p):
    M=np.zeros((16,16))
    for x in range(16):
        bits=[(x>>(n-1-k))&1 for k in range(n)]; y=sum(bits[p[k]]<<(n-1-k) for k in range(n)); M[y,x]=1
    return M
gens=[]
for i in range(n): gens.append(('u',local(C,i)))
for i in range(n-1):
    p=list(range(n)); p[i],p[i+1]=p[i+1],p[i]; gens.append(('u',perm_matrix(p)))
gens.append(('a',pmat_from([S]*n)))     # antiunitary: M -> U conj(M) U^dagger
def act(g,nm,eps):
    kind,U=g; M=eps*Pm[nm]
    M=U@(M.conj() if kind=='a' else M)@U.conj().T
    return signed_pauli_id(M)
# orbits of signed Paulis
seen=set(); reps=[]
for nm in names:
    for eps in (1,-1):
        if (nm,eps) in seen: continue
        orb={(nm,eps)}; frontier=[(nm,eps)]
        while frontier:
            x=frontier.pop()
            for g in gens:
                y=act(g,*x)
                if y not in orb: orb.add(y); frontier.append(y)
        seen|=orb; reps.append(((nm,eps),len(orb)))
print("signed-Pauli classes under Sym(T4):",len(reps)); print(reps)
# for each class: psi = Pi_{eps Q} T4, its rank within the eps-eigen stabilizer states
def min_rank_decomps(psi,E,maxr=3):
    """all decompositions of psi of minimal rank <= maxr using states S4[E]. returns (rank, list of index tuples (global indices))"""
    Sub=S4[E]; Sc=Sub.conj()
    # rank 1
    key=canon(psi)
    if key in D4 and D4[key] in set(E): return 1,[(D4[key],)]
    # rank 2: b in span(a,psi)
    out=set(); M=len(E)
    u2s=psi[None,:]-(Sc@psi)[:,None]*Sub; nn=np.linalg.norm(u2s,axis=1); u2s/=nn[:,None]
    ov=np.abs(Sub@Sc.T)**2+np.abs(u2s@Sc.T)**2   # (a,b)
    aa,bb=np.nonzero(ov>1-1e-7)
    for a,b in zip(aa,bb):
        if a<b and abs(Sub[a].conj()@Sub[b])<1-1e-7: out.add((E[a],E[b]))
    if out: return 2,sorted(out)
    if maxr<3: return None,[]
    # rank 3: c in span(a,b,psi), c not in span(a,b)
    for a in range(M):
        u1=Sub[a]; U2=Sub-np.outer(Sub@u1.conj(),u1); n2=np.linalg.norm(U2,axis=1); ok=n2>1e-7; U2[ok]/=n2[ok][:,None]
        t=psi-(u1.conj()@psi)*u1; U3=t[None,:]-(U2.conj()@t)[:,None]*U2; n3=np.linalg.norm(U3,axis=1); ok3=n3>1e-7; U3[ok3]/=n3[ok3][:,None]
        ov1=np.abs(Sc@u1)**2; ov2=np.abs(U2@Sc.T)**2; ov3=np.abs(U3@Sc.T)**2
        resid=1-ov1[None,:]-ov2-ov3; indep=(1-ov1[None,:]-ov2)>1e-6
        bb,cc=np.nonzero((resid<1e-7)&indep&ok[:,None]&ok3[:,None])
        for b,c in zip(bb,cc):
            if a<b<c: out.add((E[a],E[b],E[c]))
    if out: return 3,sorted(out)
    return None,[]
results={}
for (nm,eps),osz in reps:
    t0=time.time()
    E=np.flatnonzero(sgn[nm]==eps)
    psi=0.5*(T4+eps*Pm[nm]@T4)
    r,decs=min_rank_decomps(psi,E)
    results[(nm,eps)]=(r,decs,osz)
    print(f"Q={nm} eps={eps:+d} orbit {osz:3d}: |E|={len(E)}, ||psi||^2={np.linalg.norm(psi)**2:.3f}, rank_eps(psi)={r}, #decomps={len(decs)}  ({time.time()-t0:.1f}s)",flush=True)
pickle.dump((reps,results,{k:v for k,v in sgn.items()}),open(SC+'t4_step1.pkl','wb'))
print("min over classes of rank_eps:",min(r for r,_,_ in results.values() if r), "=> chi(T4) >=",1+min(r for r,_,_ in results.values() if r))
