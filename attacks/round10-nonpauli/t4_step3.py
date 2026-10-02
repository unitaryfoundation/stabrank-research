import numpy as np, itertools, time, pickle, collections
exec(open('t4_step1.py').read().split('# sign table')[0])
reps,results,sgn=pickle.load(open(SC+'t4_step1.pkl','rb'))
good=pickle.load(open(SC+'t4_decs.pkl','rb'))
# ---- completeness gap: residual of rank 2 in the -eps eigenspace, for classes with rank_eps(psi)=2
def rank2_in(R,E):
    Sub=S4[E]; Sc=Sub.conj()
    u2s=R[None,:]-(Sc@R)[:,None]*Sub; nn=np.linalg.norm(u2s,axis=1); ok=nn>1e-9; u2s[ok]/=nn[ok][:,None]
    ov=np.abs(Sub@Sc.T)**2+np.abs(u2s@Sc.T)**2
    aa,bb=np.nonzero((ov>1-1e-7)&ok[:,None])
    return [(E[a],E[b]) for a,b in zip(aa,bb) if a<b and abs(Sub[a].conj()@Sub[b])<1-1e-7]
extra=set()
for (nm,eps),osz in reps:
    r,decs,_=results[(nm,eps)]
    if r!=2: continue
    Q=Pm[nm]; psi=0.5*(T4+eps*Q@T4); Em=np.flatnonzero(sgn[nm]==-eps)
    fib=collections.defaultdict(list); Pall=0.5*(S4+eps*(Q@S4.T).T); nrm=np.linalg.norm(Pall,axis=1)
    for i in range(N):
        if nrm[i]<1e-9: continue
        t=D4[canon(Pall[i])]; fib[t].append((i,S4[t].conj()@Pall[i]))
    cnt=0
    for dec in decs:
        A=np.stack([S4[j] for j in dec],1); d=np.linalg.lstsq(A,psi,rcond=None)[0]
        for (i0,m0),(i1,m1) in itertools.product(fib[dec[0]],fib[dec[1]]):
            R=T4-(d[0]/m0)*S4[i0]-(d[1]/m1)*S4[i1]
            if np.linalg.norm(R)<1e-8 or canon(R) in D4: continue
            for a,b in rank2_in(R,Em):
                if len({i0,i1,a,b})==4: extra.add(frozenset((i0,i1,a,b))); cnt+=1
    print(f"class Q={nm} eps={eps:+d}: rank-2 residual lifts found {cnt}")
allg=set(good)
for dec in extra:
    A=np.stack([S4[j] for j in dec],1); x,_,rk,_=np.linalg.lstsq(A,T4,rcond=None)
    if rk==4 and np.linalg.norm(A@x-T4)<1e-8: allg.add(dec)
print("decompositions before closure:",len(allg))
# ---- symmetry closure
S=np.diag([1,1j]); C=X@S.conj().T
def perm_matrix(p):
    M=np.zeros((16,16))
    for x in range(16):
        bits=[(x>>(n-1-k))&1 for k in range(n)]; y=sum(bits[p[k]]<<(n-1-k) for k in range(n)); M[y,x]=1
    return M
def pmat_from(ops):
    M=np.array([[1.+0j]])
    for o in ops: M=np.kron(M,o)
    return M
gens=[]
for i in range(n):
    ops=[I]*n; ops[i]=C; gens.append(('u',pmat_from(ops)))
for i in range(n-1):
    p=list(range(n)); p[i],p[i+1]=p[i+1],p[i]; gens.append(('u',perm_matrix(p)))
gens.append(('a',pmat_from([S]*n)))
def check_fix(g):
    kind,U=g; v=U@(T4.conj() if kind=='a' else T4); return abs(abs(v.conj()@T4)-1)<1e-9
assert all(check_fix(g) for g in gens)
perms=[]
for kind,U in gens:
    img=(U@(S4.conj() if kind=='a' else S4).T).T
    perms.append(np.array([D4[canon(v)] for v in img]))
def orbit(dec):
    orb={dec}; fr=[dec]
    while fr:
        x=fr.pop()
        for p in perms:
            y=frozenset(int(p[j]) for j in x)
            if y not in orb: orb.add(y); fr.append(y)
    return orb
closed=set(); orbits=[]
for dec in sorted(allg,key=lambda d:sorted(d)):
    if dec in closed: continue
    o=orbit(dec); orbits.append(o); closed|=o
print("total optimal decompositions of T^4 (after closure):",len(closed),"; orbits:",len(orbits),"; sizes:",sorted(len(o) for o in orbits))
print("found-set closed under symmetry?", closed==allg)
# ---- classification per orbit
def profile(i):
    """(w1,w2,w3,w4) stabilizer weight counts; product structure"""
    wc=[0]*5
    for nm in names:
        if sgn[nm][i]!=0: wc[sum(c!='I' for c in nm)]+=1
    # product across bipartition A|B iff reduced state pure iff #stabilizers supported in A == 2^|A|-1 ... use: count Paulis in L supported inside A
    prods=[]
    for k in (1,2):
        for A in itertools.combinations(range(n),k):
            inA=sum(1 for nm in names if sgn[nm][i]!=0 and all(c=='I' for q,c in enumerate(nm) if q not in A))
            if inA==2**k-1: prods.append(A)
    return tuple(wc[1:]),tuple(prods)
def show(v):
    out=[]
    for k in range(16):
        if abs(v[k])>1e-9:
            z=v[k]/np.abs(v).max(); out.append(f"{z.real:+.0f}{z.imag:+.0f}i|{format(k,'04b')}>".replace('+0i','').replace('+1i','+i').replace('-1i','-i'))
    return ' '.join(out)
pickle.dump((closed,orbits),open(SC+'t4_orbits.pkl','wb'))
for oi,o in enumerate(sorted(orbits,key=len)):
    dec=sorted(next(iter(o)))
    A=np.stack([S4[j] for j in dec],1); c=np.linalg.lstsq(A,T4,rcond=None)[0]
    G=np.abs(A.conj().T@A); offd=np.round(G[np.triu_indices(4,1)],3)
    print(f"\nOrbit {oi}: size {len(o)}")
    print("  |c_j|^2 =",np.round(np.abs(c)**2,4),"  |<s_i|s_j>| (pairs) =",offd)
    for j,cj in zip(dec,c):
        wc,pr=profile(j)
        print(f"  term {j:5d}: weights(1,2,3,4)={wc} product-factors={pr}  {show(S4[j])}")
