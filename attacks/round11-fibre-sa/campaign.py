"""Many decompositions of the kept slice, short fibre anneals on each.
usage: campaign.py n name eps p k n_dec n_seeds iters [p_fibre]"""
import sys, time, numpy as np
from multiprocessing import Pool
from fibre_sa import *
from validate import decompose
def work(a):
    n,name,eps,p,k,ds,n_seeds,iters,pf=a
    psi=t_state(n); A,B,U,beta=slices(psi,name,eps); tl=Tools(n-1)
    dec=decompose(A,n-1,p,ds)
    if dec is None: return None
    ts,d=dec; F=[tl.fibre(t) for t in ts]; out=[]
    key=tuple(sorted(tuple(np.round(t/t[np.argmax(np.abs(t)>1e-9)],4)) for t in ts))
    for s in range(n_seeds):
        res=fibre_anneal(B,ts,d,k,tl,np.random.default_rng(ds*100+s),iters=iters,fibres=F,p_fibre=pf)
        ok=False
        if res['cost']<1e-16:
            terms=assemble(ts,d,res,U,beta); ok=verify(psi,terms)[0]
        out.append((ok,float(np.sqrt(res['cost'])),int(np.sum(res['idx']>0)),res['its'],np.array(assemble(ts,d,res,U,beta)) if ok else None))
    return key,out
if __name__=='__main__':
    n=int(sys.argv[1]); name=sys.argv[2]; eps,p,k,n_dec,n_seeds,iters=map(int,sys.argv[3:9]); pf=float(sys.argv[9]) if len(sys.argv)>9 else 0.15
    t0=time.time()
    with Pool(10) as pool: res=pool.map(work,[(n,name,eps,p,k,1000+i,n_seeds,iters,pf) for i in range(n_dec)])
    res=[r for r in res if r]; byk={}
    for key,out in res: byk.setdefault(key,[]).extend(out)
    hits=[o for v in byk.values() for o in v if o[0]]
    dech=sum(1 for v in byk.values() if any(o[0] for o in v))
    print(f"T^{n} {'+' if eps==1 else '-'}{name} p={p} k={k}: {len(res)} stage-1 successes, {len(byk)} distinct decompositions of A; "
          f"{dech} of them lift; {len(hits)}/{sum(len(v) for v in byk.values())} runs hit; mixed-term counts {sorted(set(o[2] for o in hits))}; "
          f"median its {int(np.median([o[3] for o in hits])) if hits else 0}; best miss {min([o[1] for v in byk.values() for o in v if not o[0]] or [0]):.3f}; {time.time()-t0:.0f}s",flush=True)
    if hits: np.save(f"hits_T{n}_{'p' if eps==1 else 'm'}{name}_p{p}k{k}.npy",np.array([o[4] for o in hits]))
