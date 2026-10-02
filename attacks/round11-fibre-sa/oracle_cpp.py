"""Oracle recovery with the C++ annealer. usage: oracle_cpp.py sols.npy k iters n_seeds pf"""
import sys, numpy as np, time
from fibre_sa import *
from tune import instances
from stabrank.stabrank_core import fibre_anneal as cpp_anneal
import os
T0=float(os.environ.get('T0',0.1)); T1=float(os.environ.get('T1',1e-3))
path=sys.argv[1]; k,iters,ns=map(int,sys.argv[2:5]); pf=float(sys.argv[5])
for name,eps,B,ts,d,n in instances(path,k,limit=6):
    t0=time.time(); hits=0; its=[]
    for s in range(ns):
        resid,idx,fe,killed,it=cpp_anneal(B,list(ts),np.asarray(d,complex),k,n-1,iterations=iters,fibre_move_prob=pf,seed=s,initial_temperature=T0,final_temperature=T1)
        if resid<1e-8: hits+=1; its.append(it)
    print(f"{'+' if eps==1 else '-'}{name} p={len(ts)} k={k}: hits {hits}/{ns}, median its {int(np.median(its)) if its else 0}, {(time.time()-t0)/ns:.2f}s/run",flush=True)
