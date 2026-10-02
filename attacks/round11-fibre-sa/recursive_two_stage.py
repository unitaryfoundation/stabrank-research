"""Recursive stage 1 in two passes: (a) sample decompositions of T^{n-2}, dedupe, optionally keep only those with
equal |c_j| (the orthogonal family); (b) lift each distinct one with many chains.
usage: recursive_two_stage.py n name eps r n_samples chains iters pf equal_only(0/1)"""
import sys, time, os, numpy as np
from multiprocessing import Pool
from fibre_sa import *
from validate import decompose
from recursive_stage1 import factor, r_small
T0=float(os.environ.get('T0',0.05)); T1=float(os.environ.get('T1',0.005))
def sample(a):
    n,seed=a; m2=n-2
    dec=decompose(t_state(m2),m2,r_small(n),seed)
    if dec is None: return None
    ts,d=dec; key=tuple(sorted(tuple(np.round(t/t[np.argmax(np.abs(t)>1e-9)],4)) for t in ts))
    return key,np.array(ts),np.abs(d)
def lift(a):
    from stabrank.stabrank_core import fibre_anneal as cpp_anneal
    n,name,eps,r,small,chains,iters,pf,seed=a
    psi=t_state(n); A,B,U,beta=slices(psi,name,eps); m=n-1
    q,phi,rest=factor(A,m); ts=[]
    for t in small:
        full=np.tensordot(phi/np.linalg.norm(phi),t.reshape([2]*(m-1)),axes=0); ts.append(np.moveaxis(full,0,q).reshape(-1))
    M=np.array(ts).T; d=np.linalg.lstsq(M,A,rcond=None)[0]
    if np.linalg.norm(M@d-A)>1e-9: return None
    k=r-len(ts); hits=[]; best=1.0
    for c in range(chains):
        resid,idx,fe,killed,it=cpp_anneal(B,ts,d.astype(complex),k,m,iterations=iters,fibre_move_prob=pf,seed=seed*977+c,initial_temperature=T0,final_temperature=T1)
        best=min(best,resid)
        if resid<1e-8:
            terms=[unslice(t,f,U,beta) for t,f in zip(ts,fe)]+[unslice(np.zeros_like(u),u,U,beta) for u in killed]
            terms=[t/np.linalg.norm(t) for t in terms]
            if verify(psi,terms)[0]: hits.append((np.array(terms),sum(1 for i in idx if i>0)))
    return hits,best
if __name__=='__main__':
    n=int(sys.argv[1]); name=sys.argv[2]; eps,r,ns,chains,iters=map(int,sys.argv[3:8]); pf=float(sys.argv[8]); eq=int(sys.argv[9])
    t0=time.time()
    with Pool(10) as pool:
        S=[s for s in pool.map(sample,[(n,20000+i) for i in range(ns)]) if s]
        decs={}
        for key,ts,c in S:
            if eq and np.max(c)-np.min(c)>1e-6: continue
            decs.setdefault(key,ts)
        print(f"{len(S)} samples, {len({s[0] for s in S})} distinct decompositions of T^{n-2}; lifting {len(decs)} ({'equal-|c| only' if eq else 'all'}), {chains} chains x {iters} moves  [{time.time()-t0:.0f}s]",flush=True)
        res=pool.map(lift,[(n,name,eps,r,ts,chains,iters,pf,i) for i,ts in enumerate(decs.values())])
    res=[x for x in res if x]; hits=[h for x in res for h in x[0]]
    print(f"T^{n} {'+' if eps==1 else '-'}{name} rank {r}: {sum(1 for x in res if x[0])}/{len(res)} decompositions lift; {len(hits)} verified hits, mixed-term counts {sorted(set(h[1] for h in hits))}; best miss {min([x[1] for x in res if not x[0]] or [0]):.3f}; {time.time()-t0:.0f}s",flush=True)
    if hits: np.save(f"hits_rec2_T{n}_{'p' if eps==1 else 'm'}{name}_r{r}.npy",np.array([h[0] for h in hits]))
