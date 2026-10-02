"""Calibration at n=7: recover known rank-12 decompositions through slices that kill k of their terms,
given the right decomposition of the kept slice.  usage: oracle7.py k n_seeds iters [limit]"""
import sys, os, numpy as np, time
from multiprocessing import Pool
from fibre_sa import *
from tune import instances
T0=float(os.environ.get('T0',0.05)); T1=float(os.environ.get('T1',0.005))
def work(a):
    from stabrank.stabrank_core import fibre_anneal as cpp_anneal
    (name,eps,B,ts,d,n),k,iters,seed=a; t0=time.time()
    resid,idx,fe,killed,it=cpp_anneal(B,list(ts),np.asarray(d,complex),k,n-1,iterations=iters,fibre_move_prob=0.5,seed=seed,initial_temperature=T0,final_temperature=T1)
    return resid<1e-8,resid,it,time.time()-t0
if __name__=='__main__':
    k,ns,iters=map(int,sys.argv[1:4]); limit=int(sys.argv[4]) if len(sys.argv)>4 else 5
    inst=instances('../attacks/round11-fibre-sa/n7/qpg_T7_r12.npy',k,limit=limit)
    with Pool(10) as pool: out=pool.map(work,[(I,k,iters,s) for I in inst for s in range(ns)])
    for i,(name,eps,B,ts,d,n) in enumerate(inst):
        o=out[i*ns:(i+1)*ns]
        print(f"{'+' if eps==1 else '-'}{name} p={len(ts)} k={k}: hits {sum(x[0] for x in o)}/{ns}, best miss {min([x[1] for x in o if not x[0]] or [0]):.3f}, median its of hits {int(np.median([x[2] for x in o if x[0]])) if any(x[0] for x in o) else 0}, {np.mean([x[3] for x in o]):.0f}s/run",flush=True)
