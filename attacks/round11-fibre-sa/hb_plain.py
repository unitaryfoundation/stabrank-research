"""Heat-bath neighbourhood SA without slicing (p = 0): all r terms free n-qubit stabilizer states."""
import sys, time, numpy as np
from multiprocessing import Pool
from fibre_sa import *
def run(a):
    n,r,iters,seed=a; psi=t_state(n); tl=Tools(n); t0=time.time()
    res=fibre_anneal(psi,[],np.zeros(0,complex),r,tl,np.random.default_rng(seed),iters=iters,p_fibre=0.0)
    ok=res['cost']<1e-16 and verify(psi,[u for u in res['us']])[0]
    return seed,ok,np.sqrt(res['cost']),res['its'],time.time()-t0
if __name__=='__main__':
    n,r,iters,ns=map(int,sys.argv[1:5])
    with Pool(10) as p: out=p.map(run,[(n,r,iters,s) for s in range(ns)])
    for o in out: print("seed %d ok=%s resid %.3f its %d %.0fs"%o)
    print(f"T^{n} rank {r}: {sum(o[1] for o in out)}/{ns} hits")
