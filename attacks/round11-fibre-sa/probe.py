import sys, numpy as np, time
from fibre_sa import *
from validate import decompose
n=int(sys.argv[1]); name=sys.argv[2]; eps=int(sys.argv[3]); p=int(sys.argv[4]); k=int(sys.argv[5]); iters=int(sys.argv[6])
T0=float(sys.argv[7]); pf=float(sys.argv[8]); nseeds=int(sys.argv[9])
psi=t_state(n); A,B,U,beta=slices(psi,name,eps); tl=Tools(n-1)
dec=None; s=0
while dec is None: dec=decompose(A,n-1,p,100+s); s+=1
ts,d=dec; F=[tl.fibre(t) for t in ts]
hits=0; t0=time.time(); its=[]; costs=[]
for s in range(nseeds):
    res=fibre_anneal(B,ts,d,k,tl,np.random.default_rng(s),iters=iters,T0=T0,T1=float(sys.argv[10]),p_fibre=pf,fibres=F)
    costs.append(np.sqrt(res['cost']))
    if res['cost']<1e-16: hits+=1; its.append(res['its'])
print(f"{name} eps={eps} p={p} k={k} T0={T0} pf={pf}: hits {hits}/{nseeds}, median its {int(np.median(its)) if its else 0}, resid {np.round(sorted(costs)[:6],3)}, {(time.time()-t0)/nseeds:.1f}s/run")
