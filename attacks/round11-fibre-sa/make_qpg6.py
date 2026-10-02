import numpy as np
from fibre_sa import *
from validate import decompose
n=6; psi=t_state(n); A,B,U,beta=slices(psi,'ZZZZZZ',1); tl=Tools(5)
sols=[]
for s in range(3):
    dec=None; q=0
    while dec is None: dec=decompose(A,5,3,100+s*10+q); q+=1
    ts,d=dec
    res=fibre_anneal(B,ts,d,3,tl,np.random.default_rng(s),iters=6000,p_fibre=0.0)
    terms=assemble(ts,d,res,U,beta); ok,err,c=verify(psi,terms); print(ok,err)
    if ok: sols.append(np.array(terms))
np.save('qpg_T6_r6.npy',np.array(sols))
