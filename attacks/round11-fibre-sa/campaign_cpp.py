"""Blind campaign with the C++ annealer: many stage-1 decompositions of the kept slice, several chains on each.
usage: campaign_cpp.py n name eps p k n_dec chains iters pf"""
import sys, time, numpy as np
from multiprocessing import Pool
from fibre_sa import *
from validate import decompose
def work(a):
    from stabrank.stabrank_core import fibre_anneal as cpp_anneal
    n,name,eps,p,k,ds,chains,iters,pf=a
    psi=t_state(n); A,B,U,beta=slices(psi,name,eps)
    dec=decompose(A,n-1,p,ds)
    if dec is None: return None
    ts,d=dec
    key=tuple(sorted(tuple(np.round(t/t[np.argmax(np.abs(t)>1e-9)],4)) for t in ts))
    hits=[]; best=1.0
    for c in range(chains):
        resid,idx,fe,killed,it=cpp_anneal(B,list(ts),np.asarray(d,complex),k,n-1,iterations=iters,fibre_move_prob=pf,seed=ds*977+c)
        best=min(best,resid)
        if resid<1e-8:
            terms=[unslice(t,f,U,beta) for t,f in zip(ts,fe)]+[unslice(np.zeros_like(u),u,U,beta) for u in killed]
            terms=[t/np.linalg.norm(t) for t in terms]
            if verify(psi,terms)[0]: hits.append((np.array(terms),sum(1 for i in idx if i>0)))
    return key,hits,best
if __name__=='__main__':
    n=int(sys.argv[1]); name=sys.argv[2]; eps,p,k,n_dec,chains,iters=map(int,sys.argv[3:9]); pf=float(sys.argv[9])
    t0=time.time()
    with Pool(10) as pool: res=[r for r in pool.map(work,[(n,name,eps,p,k,5000+i,chains,iters,pf) for i in range(n_dec)]) if r]
    keys={r[0] for r in res}; lifted={r[0] for r in res if r[1]}; hits=[h for r in res for h in r[1]]
    print(f"T^{n} {'+' if eps==1 else '-'}{name} p={p} k={k}: {len(res)}/{n_dec} stage-1 successes, {len(keys)} distinct decompositions of A, {len(lifted)} lift; "
          f"{len(hits)} verified hits, mixed-term counts {sorted(set(h[1] for h in hits))}; best miss {min([r[2] for r in res if not r[1]] or [0]):.3f}; {time.time()-t0:.0f}s",flush=True)
    if hits: np.save(f"../attacks/round11-fibre-sa/hits_T{n}_{'p' if eps==1 else 'm'}{name}_p{p}k{k}.npy",np.array([h[0] for h in hits]))
