"""Exact rank (<=4 or >=5) of the 5-qubit projections A' of cat_7 for each 6-qubit orbit representative,
using the 5-qubit level and the 5-qubit projector orbit representatives from cat7_sym.py.
Run from stabrank/: uv run python ../attacks/round10-nonpauli/cat7_exact.py [rep ...]"""
import sys, os, pickle, itertools, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, S2, S3, S4, clifford_to_Zlast, slices
from stabrank.stabrank_core import ProjectionLevels
from cpp_levels import level
prep=pickle.load(open(SC+'cat7_prep.pkl','rb')); A6=prep['A']
sym=pickle.load(open(SC+'cat7_sym.pkl','rb'))
t0=time.time(); S5=np.load(SC+'stab5.npy'); print(f"S5 loaded {S5.shape} ({time.time()-t0:.0f}s)",flush=True)
t0=time.time(); L=ProjectionLevels([None,None,level(2,S2),level(3,S3),level(4,S4),level(5,S5)]); print(f"levels 2-5 built ({time.time()-t0:.0f}s)",flush=True)
reps=[r for r,_ in prep['reps']]
if len(sys.argv)>1: reps=[r for r in reps if r in sys.argv[1:]]
out={}
for rep in reps:
    info=sym[rep]; eps,nm,b=info['eps'],info['nm'],info['beta']
    Up,sg=clifford_to_Zlast(nm); Ap,Bp,beta=slices(A6,6,Up,eps,sg); assert beta==b
    idx=[i for i,_ in info['reps5']]
    t0=time.time(); r=None
    if L.subspaces(5,Ap,1): r=1
    elif L.spanning_pairs(5,Ap): r=2
    else:
        W3=L.subspaces_using(5,Ap,3,idx)
        if W3: r=3
        else:
            W4=L.subspaces_using(5,Ap,4,idx); r=4 if W4 else None
    out[rep]=r; print(f"{rep}: chi(A') = {r if r else '>=5'}  ({time.time()-t0:.0f}s)",flush=True)
    pickle.dump(out,open(SC+'cat7_exact_'+'_'.join(a.replace('+','p').replace('-','m') for a in sys.argv[1:])+'.pkl','wb'))
vals=[v if v else 5 for v in out.values()]
print("chi(cat_7) >= 1 + min =",1+min(vals),"(>=6 means chi(cat_7)=6 by the QPG upper bound)",flush=True)
