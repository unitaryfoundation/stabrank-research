"""Targeted search on the ZZ pair slice: stage 1 restricted to decompositions of T^5 whose sorted |c|^2 pattern matches
that of a given hit (family), lifted with k killed states.  usage: targeted.py hits.npy index k n_samples max_decs chains iters"""
import sys, os, time, numpy as np
from multiprocessing import Pool
from fibre_sa import *
from validate import decompose
from recursive_stage1 import factor
T0=float(os.environ.get('T0',0.05)); T1=float(os.environ.get('T1',0.002)); PF=float(os.environ.get('PF',0.5))
n=7; m=6; NAME='ZZIIIII'; EPS=1
def pattern_of_hit(terms):
    psi=t_state(n); A,B,U,beta=slices(psi,NAME,EPS); q,phi,rest=factor(A,m); small=[]
    for t in terms:
        a=(U@t).reshape(-1,2)[:,beta]
        if np.linalg.norm(a)<1e-9: continue
        Mx=np.moveaxis((a/np.linalg.norm(a)).reshape([2]*m),q,0).reshape(2,-1); small.append(np.linalg.svd(Mx)[2][0])
    c=np.linalg.lstsq(np.array(small).T,t_state(5),rcond=None)[0]
    return np.sort(np.abs(c)**2),small
def sample(a):
    seed,pat=a; dec=decompose(t_state(5),5,6,seed)
    if dec is None: return None
    ts,d=dec
    if np.max(np.abs(np.sort(np.abs(d)**2)-pat))>1e-6: return None
    return tuple(sorted(tuple(np.round(t/t[np.argmax(np.abs(t)>1e-9)],4)) for t in ts)),np.array(ts)
def lift(a):
    from stabrank.stabrank_core import fibre_anneal as cpp_anneal
    small,k,chains,iters,seed=a
    psi=t_state(n); A,B,U,beta=slices(psi,NAME,EPS); q,phi,rest=factor(A,m)
    ts=[np.moveaxis(np.tensordot(phi/np.linalg.norm(phi),t.reshape([2]*5),axes=0),0,q).reshape(-1) for t in small]
    M=np.array(ts).T; d=np.linalg.lstsq(M,A,rcond=None)[0]; assert np.linalg.norm(M@d-A)<1e-9
    hits=[]; best=1.0
    for c in range(chains):
        resid,idx,fe,killed,it=cpp_anneal(B,ts,d.astype(complex),k,m,iterations=iters,fibre_move_prob=PF,seed=seed*977+c,initial_temperature=T0,final_temperature=T1)
        best=min(best,resid)
        if resid<1e-8:
            terms=[unslice(t,f,U,beta) for t,f in zip(ts,fe)]+[unslice(np.zeros_like(u),u,U,beta) for u in killed]
            terms=[t/np.linalg.norm(t) for t in terms]
            if verify(psi,terms)[0]: hits.append(np.array(terms))
    return hits,best
if __name__=='__main__':
    H=np.load(sys.argv[1]); i,k,ns,maxd,chains,iters=map(int,sys.argv[2:8]); t0=time.time()
    pat,small0=pattern_of_hit(H[i]); print("target |c|^2 pattern",np.round(pat,4),flush=True)
    with Pool(10) as pool:
        decs={'hit':np.array(small0)}
        for s in pool.map(sample,[(52000+j,pat) for j in range(ns)]):
            if s: decs.setdefault(s[0],s[1])
        decs=list(decs.values())[:maxd]
        print(f"[family k={k} rank {6+k}] {len(decs)} decompositions in the family (incl. the hit's own), {chains} chains x {iters} moves ({time.time()-t0:.0f}s)",flush=True)
        res=pool.map(lift,[(sm,k,chains,iters,j) for j,sm in enumerate(decs)])
    hits=[h for r in res for h in r[0]]
    print(f"[family k={k} rank {6+k}] {sum(1 for r in res if r[0])}/{len(res)} lift (own decomposition: {'yes' if res[0][0] else 'no'}), {len(hits)} verified hits; lowest residuals {np.round(sorted(r[1] for r in res if not r[0])[:6],4)}; {time.time()-t0:.0f}s",flush=True)
    if hits: np.save(f"../attacks/round11-fibre-sa/n7/HITS_family_k{k}.npy",np.array(hits))
