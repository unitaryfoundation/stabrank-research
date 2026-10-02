"""Scaling check at n=7: cat slice, p=6 (decomposition of cat_7 on 6 qubits), fibres frozen, k=6 -> the rank-12 bound."""
import numpy as np, time
from fibre_sa import *
from validate import decompose
n=7; psi=t_state(n); A,B,U,beta=slices(psi,'Z'*7,1); tl=Tools(6); t0=time.time(); dec=None
for s in range(12):
    dec=decompose(A,6,6,300+s)
    print(f"stage 1 seed {s}: {'ok' if dec else 'fail'} ({time.time()-t0:.0f}s)",flush=True)
    if dec: break
if dec:
    ts,d=dec
    for s in range(3):
        t1=time.time(); res=fibre_anneal(B,ts,d,6,tl,np.random.default_rng(s),iters=6000,p_fibre=0.0)
        ok=res['cost']<1e-16 and verify(psi,assemble(ts,d,res,U,beta))[0]
        print(f"frozen-fibre k=6: ok={ok} resid {np.sqrt(res['cost']):.3f} its {res['its']} {time.time()-t1:.0f}s",flush=True)
