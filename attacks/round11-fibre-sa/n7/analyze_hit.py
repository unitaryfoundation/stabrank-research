"""Structure of a hit relative to its slice: types of terms, and the decomposition of T^5 it was lifted from."""
import sys, numpy as np
from fibre_sa import *
from recursive_stage1 import factor
H=np.load(sys.argv[1]); name=sys.argv[2]; eps=int(sys.argv[3]); n=7; m=6
psi=t_state(n); A,B,U,beta=slices(psi,name,eps); q,phi,rest=factor(A,m)
for h,terms in enumerate(H):
    kept=[];typ=[]
    for t in terms:
        v=(U@t).reshape(-1,2); a,b=v[:,beta],v[:,1-beta]; na,nb=np.linalg.norm(a)>1e-9,np.linalg.norm(b)>1e-9
        typ.append('mixed' if na and nb else 'kept' if na else 'killed')
        if na: kept.append(a/np.linalg.norm(a))
    small=[]
    for a in kept:
        Mx=np.moveaxis(a.reshape([2]*m),q,0).reshape(2,-1); u,s,vh=np.linalg.svd(Mx); assert s[1]<1e-9; small.append(vh[0])
    Ms=np.array(small).T; T5=t_state(5); c=np.linalg.lstsq(Ms,T5,rcond=None)[0]
    G=np.abs(Ms.conj().T@Ms)
    supp=[int(np.sum(np.abs(s)>1e-9)) for s in small]
    print(f"hit {h}: types {typ.count('kept')} kept / {typ.count('mixed')} mixed / {typ.count('killed')} killed")
    print(f"   T^5 decomposition: resid {np.linalg.norm(Ms@c-T5):.1e}, |c|^2 = {np.round(np.sort(np.abs(c)**2),4)}, supports {sorted(supp)}, orthogonal pairs {int(np.sum(G<1e-9)//2)} of 15")
