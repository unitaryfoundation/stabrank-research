"""Rank-12 decompositions of T^7 through the cat slice with frozen fibres (C++ engine); then slice coverage."""
import sys, numpy as np, time
sys.path.insert(0, '..') if False else None
from fibre_sa import *
from validate import decompose
from stabrank.stabrank_core import fibre_anneal as cpp_anneal
n=7; psi=t_state(n); A,B,U,beta=slices(psi,'Z'*7,1); sols=[]
for s in range(4):
    dec=None; q=0
    while dec is None: dec=decompose(A,6,6,400+10*s+q); q+=1
    ts,d=dec; t0=time.time()
    resid,idx,fe,killed,it=cpp_anneal(B,list(ts),d.astype(complex),6,6,iterations=20000,fibre_move_prob=0.0,seed=s,num_chains=4)
    terms=[unslice(t,f,U,beta) for t,f in zip(ts,fe)]+[unslice(np.zeros_like(u),u,U,beta) for u in killed]
    terms=[t/np.linalg.norm(t) for t in terms]; ok=resid<1e-8 and verify(psi,terms)[0]
    print(f"seed {s}: resid {resid:.2e} verified={ok} ({time.time()-t0:.0f}s)",flush=True)
    if ok: sols.append(np.array(terms))
np.save('../attacks/round11-fibre-sa/n7/qpg_T7_r12.npy',np.array(sols))
