"""Rank-r search for T^7 in the slice picture (C++ engine).
usage: campaign7.py mode name eps p k n_samples max_decs chains iters
  mode = direct : decompose the kept slice A itself into p terms (cat slice, ...)
         pair   : A = phi (x) rest; decompose rest (= T^5 up to a factor) into p terms
         w1     : A = c T^6; decompositions of T^6 from the cat slice of T^6 with frozen fibres (p = 6)"""
import sys, os, time, numpy as np
from multiprocessing import Pool
from fibre_sa import *
from validate import decompose
from recursive_stage1 import factor
T0=float(os.environ.get('T0',0.05)); T1=float(os.environ.get('T1',0.002)); PF=float(os.environ.get('PF',0.5))
n=7; m=6
def keyof(ts): return tuple(sorted(tuple(np.round(t/t[np.argmax(np.abs(t)>1e-9)],4)) for t in ts))
def sample(a):
    from stabrank.stabrank_core import fibre_anneal as cpp_anneal
    mode,name,eps,p,seed=a
    psi=t_state(n); A,B,U,beta=slices(psi,name,eps)
    if mode=='direct':
        dec=decompose(A,m,p,seed)
        if dec is None: return None
        ts=dec[0]
    elif mode=='pair':
        q,phi,rest=factor(A,m); dec=decompose(rest,m-1,p,seed)
        if dec is None: return None
        ts=[np.moveaxis(np.tensordot(phi/np.linalg.norm(phi),t.reshape([2]*(m-1)),axes=0),0,q).reshape(-1) for t in dec[0]]
    else:
        T6=A/np.linalg.norm(A); A6,B6,U6,b6=slices(T6,'Z'*6,1)
        dec=decompose(A6,5,3,seed)
        if dec is None: return None
        resid,idx,fe,killed,it=cpp_anneal(B6,list(dec[0]),dec[1].astype(complex),3,5,iterations=20000,fibre_move_prob=0.0,seed=seed)
        if resid>1e-8: return None
        ts=[unslice(t,f,U6,b6) for t,f in zip(dec[0],fe)]+[unslice(np.zeros_like(u),u,U6,b6) for u in killed]
        ts=[t/np.linalg.norm(t) for t in ts]
    M=np.array(ts).T; d=np.linalg.lstsq(M,A,rcond=None)[0]
    if np.linalg.norm(M@d-A)>1e-9 or np.min(np.abs(d))<1e-7 or np.linalg.matrix_rank(M,1e-7)<len(ts): return None
    return keyof(ts),np.array(ts),d
def lift(a):
    from stabrank.stabrank_core import fibre_anneal as cpp_anneal
    name,eps,ts,d,k,chains,iters,seed=a
    psi=t_state(n); A,B,U,beta=slices(psi,name,eps); hits=[]; best=1.0
    for c in range(chains):
        resid,idx,fe,killed,it=cpp_anneal(B,list(ts),d.astype(complex),k,m,iterations=iters,fibre_move_prob=PF,seed=seed*977+c,initial_temperature=T0,final_temperature=T1)
        best=min(best,resid)
        if resid<1e-8:
            terms=[unslice(t,f,U,beta) for t,f in zip(ts,fe)]+[unslice(np.zeros_like(u),u,U,beta) for u in killed]
            terms=[t/np.linalg.norm(t) for t in terms]
            if verify(psi,terms)[0]: hits.append(np.array(terms))
    return hits,best
if __name__=='__main__':
    mode,name=sys.argv[1:3]; eps,p,k,ns,maxd,chains,iters=map(int,sys.argv[3:10]); t0=time.time()
    tag=f"{mode} {'+' if eps==1 else '-'}{name} p={p} k={k} (rank {p+k})"
    with Pool(10) as pool:
        S=[s for s in pool.map(sample,[(mode,name,eps,p,31000+i) for i in range(ns)]) if s]
        decs={}
        for key,ts,d in S: decs.setdefault(key,(ts,d))
        decs=list(decs.values())[:maxd]
        print(f"[{tag}] stage 1: {len(S)}/{ns} successes, lifting {len(decs)} distinct decompositions, {chains} chains x {iters} moves ({time.time()-t0:.0f}s)",flush=True)
        res=pool.map(lift,[(name,eps,ts,d,k,chains,iters,i) for i,(ts,d) in enumerate(decs)])
    hits=[h for r in res for h in r[0]]; misses=sorted(r[1] for r in res if not r[0])
    print(f"[{tag}] {sum(1 for r in res if r[0])}/{len(res)} decompositions lift, {len(hits)} verified hits; lowest residuals {np.round(misses[:6],4)}; {time.time()-t0:.0f}s",flush=True)
    if hits: np.save(f"../attacks/round11-fibre-sa/n7/HITS_{mode}_{'p' if eps==1 else 'm'}{name}_p{p}k{k}.npy",np.array(hits))
