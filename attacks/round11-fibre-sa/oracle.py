"""Given a known decomposition, feed the fibre annealer the *right* decomposition of the kept slice for a
slice (Q, eps) that kills k of its terms, and see whether it recovers a lift.  usage: oracle.py sols.npy k n_seeds iters"""
import sys, numpy as np, time
from fibre_sa import *
from slice_coverage import signed_group
sols=np.load(sys.argv[1]); kwant=int(sys.argv[2]); ns=int(sys.argv[3]); iters=int(sys.argv[4])
terms=list(sols[0]); r=len(terms); n=int(np.log2(len(terms[0]))); psi=t_state(n); tl=Tools(n); tm=Tools(n-1)
groups=[signed_group(t,tl) for t in terms]; done=set()
for j,g in enumerate(groups):
    for i,sg in g.items():
        killed=[jj for jj,gg in enumerate(groups) if gg.get(i)==sg]
        if len(killed)!=kwant: continue
        z,x=divmod(i,2**n)
        name=''.join('IXZY'[((x>>(n-1-q))&1)+2*((z>>(n-1-q))&1)] for q in range(n)); eps=-sg
        cls=(name.count('X')+name.count('Y'),name.count('Z'),eps if 'Z' not in name else 0)
        if cls in done: continue
        A,B,U,beta=slices(psi,name,eps)
        ts=[]
        for jj in range(r):
            if jj in killed: continue
            v=(U@terms[jj]).reshape(-1,2)[:,beta]; ts.append(v/np.linalg.norm(v))
        M=np.array(ts).T
        if np.linalg.matrix_rank(M,1e-7)<len(ts): continue
        d=np.linalg.lstsq(M,A,rcond=None)[0]
        if np.linalg.norm(M@d-A)>1e-9: print("A mismatch",name); continue
        done.add(cls); F=[tm.fibre(t) for t in ts]; hits=0; t0=time.time(); mixed=set(); its=[]
        for s in range(ns):
            res=fibre_anneal(B,ts,d,kwant,tm,np.random.default_rng(s),iters=iters,fibres=F)
            if res['cost']<1e-16 and verify(psi,assemble(ts,d,res,U,beta))[0]: hits+=1; mixed.add(int(np.sum(res['idx']>0))); its.append(res['its'])
        print(f"{'+' if eps==1 else '-'}{name}: p={len(ts)} k={kwant}: hits {hits}/{ns}, mixed-term counts {sorted(mixed)}, median its {int(np.median(its)) if its else 0}, {(time.time()-t0)/ns:.1f}s/run",flush=True)
