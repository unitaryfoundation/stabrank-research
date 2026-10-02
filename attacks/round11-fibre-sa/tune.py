"""Tuning on oracle instances (known solution in the search space). usage: tune.py sols.npy k iters n_seeds"""
import sys, numpy as np, time, itertools
from multiprocessing import Pool
from fibre_sa import *
from slice_coverage import signed_group
def instances(path,kwant,limit=4):
    sols=np.load(path); terms=list(sols[0]); r=len(terms); n=int(np.log2(len(terms[0]))); psi=t_state(n); tl=Tools(n)
    groups=[signed_group(t,tl) for t in terms]; done=set(); out=[]
    for j,g in enumerate(groups):
        for i,sg in g.items():
            killed=[jj for jj,gg in enumerate(groups) if gg.get(i)==sg]
            if len(killed)!=kwant: continue
            z,x=divmod(i,2**n); name=''.join('IXZY'[((x>>(n-1-q))&1)+2*((z>>(n-1-q))&1)] for q in range(n)); eps=-sg
            cls=(name.count('X')+name.count('Y'),name.count('Z'),eps if 'Z' not in name else 0)
            if cls in done: continue
            A,B,U,beta=slices(psi,name,eps)
            ts=[(U@terms[jj]).reshape(-1,2)[:,beta] for jj in range(r) if jj not in killed]; ts=[t/np.linalg.norm(t) for t in ts]
            M=np.array(ts).T
            if np.linalg.matrix_rank(M,1e-7)<len(ts): continue
            d=np.linalg.lstsq(M,A,rcond=None)[0]; done.add(cls); out.append((name,eps,B,ts,d,n))
            if len(out)>=limit: return out
    return out
def work(a):
    (name,eps,B,ts,d,n),k,iters,seed,T0,T1,pf=a
    res=fibre_anneal(B,ts,d,k,Tools(n-1),np.random.default_rng(seed),iters=iters,T0=T0,T1=T1,p_fibre=pf)
    return res['cost']<1e-16
if __name__=='__main__':
    path=sys.argv[1]; k,iters,ns=map(int,sys.argv[2:5]); inst=instances(path,k)
    print([f"{'+' if e==1 else '-'}{nm}" for nm,e,*_ in inst])
    with Pool(10) as pool:
        for T0,T1,pf in itertools.product([0.2,0.08],[1e-2,2e-3],[0.3,0.6,0.85]):
            t0=time.time(); jobs=[(I,k,iters,s,T0,T1,pf) for I in inst for s in range(ns)]
            hits=np.array(pool.map(work,jobs)).reshape(len(inst),ns).sum(1)
            print(f"T0={T0} T1={T1} pf={pf}: hits per instance {hits.tolist()} of {ns}  ({time.time()-t0:.0f}s)",flush=True)
