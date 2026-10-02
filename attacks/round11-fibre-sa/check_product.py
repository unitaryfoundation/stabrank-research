import numpy as np
from fibre_sa import *
from tune import instances
for k in (2,1):
    for name,eps,B,ts,d,n in instances('../attacks/round11-fibre-sa/qpg_T6_r6.npy',k,limit=8):
        w=sum(c!='I' for c in name)
        # Schmidt ranks of each kept-slice term across every single-qubit cut of the 5-qubit slice space
        m=n-1; out=[]
        for t in ts:
            sr=[]
            for q in range(m):
                M=np.moveaxis(t.reshape([2]*m),q,0).reshape(2,-1); sr.append(int(np.linalg.matrix_rank(M,1e-8)))
            out.append(''.join(map(str,sr)))
        print(f"{'+' if eps==1 else '-'}{name} k={k} p={len(ts)} |d|^2={np.round(np.abs(d)**2,3)}  single-qubit Schmidt ranks per term: {out}")
