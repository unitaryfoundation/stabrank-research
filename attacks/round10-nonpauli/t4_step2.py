import numpy as np, itertools, time, pickle, collections
exec(open('t4_step1.py').read().split('# sign table')[0])
reps,results,sgn=pickle.load(open(SC+'t4_step1.pkl','rb'))
def lift(nm,eps,decs):
    """lift decompositions of psi=Pi T4 (terms in eps-eigenspace) to decompositions of T4 with one extra killed term"""
    Q=Pm[nm]; psi=0.5*(T4+eps*Q@T4)
    E=np.flatnonzero(sgn[nm]==eps); Eset=set(E.tolist())
    # fibres: s -> (t, mu) with Pi s = mu t
    fib=collections.defaultdict(list)
    Pall=0.5*(S4+eps*(Q@S4.T).T)          # Pi applied to all states
    nrm=np.linalg.norm(Pall,axis=1)
    for i in range(N):
        if nrm[i]<1e-9: continue
        key=canon(Pall[i]); t=D4.get(key)
        if t is None: raise RuntimeError("Pi s not a stabilizer state?!")
        mu=(S4[t].conj()@Pall[i])          # Pall[i] = mu * S4[t]
        fib[t].append((i,mu))
    found=set()
    for dec in decs:
        A=np.stack([S4[j] for j in dec],1); d=np.linalg.lstsq(A,psi,rcond=None)[0]
        assert np.linalg.norm(A@d-psi)<1e-8
        fibs=[fib[j] for j in dec]
        idx=[np.array([f[0] for f in F]) for F in fibs]; mus=[np.array([f[1] for f in F]) for F in fibs]
        last=len(dec)-1
        for choice in itertools.product(*[range(len(F)) for F in fibs[:-1]]):
            base=T4.copy()
            for k,ch in enumerate(choice): base=base-(d[k]/mus[k][ch])*S4[idx[k][ch]]
            Rs=base[None,:]-(d[last]/mus[last])[:,None]*S4[idx[last]]      # residuals over last fibre
            rn=np.linalg.norm(Rs,axis=1)
            for q in range(len(Rs)):
                terms=tuple(idx[k][ch] for k,ch in enumerate(choice))+(idx[last][q],)
                if rn[q]<1e-8: found.add(frozenset(terms)); continue
                key=canon(Rs[q]); s1=D4.get(key)
                if s1 is not None and s1 not in terms: found.add(frozenset(terms+(s1,)))
    return found
allfound=set(); t0=time.time()
for (nm,eps),osz in reps:
    r,decs,_=results[(nm,eps)]
    if r is None: continue
    f=lift(nm,eps,decs)
    sizes=collections.Counter(len(x) for x in f)
    print(f"Q={nm} eps={eps:+d}: lifted {len(decs)} rank-{r} decompositions of psi -> {len(f)} decompositions of T4, sizes {dict(sizes)}  ({time.time()-t0:.0f}s)",flush=True)
    allfound|=f
# verify
good=set()
for dec in allfound:
    A=np.stack([S4[j] for j in dec],1); x,_,rk,_=np.linalg.lstsq(A,T4,rcond=None)[0:4]
    if rk==len(dec) and np.linalg.norm(A@x-T4)<1e-8: good.add(dec)
print("verified decompositions of T4:",collections.Counter(len(d) for d in good))
pickle.dump(good,open(SC+'t4_decs.pkl','wb'))
