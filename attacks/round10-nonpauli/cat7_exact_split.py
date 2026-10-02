"""cat7_exact for one representative, restricted to a chunk of its 5-qubit projector representatives.
args: rep chunk_index n_chunks. A representative has rank >=5 iff every chunk reports 'none'."""
import sys, os, pickle, time, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, S2, S3, S4, clifford_to_Zlast, slices
from stabrank.stabrank_core import ProjectionLevels
from cpp_levels import level
rep,ci,nc=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
prep=pickle.load(open(SC+'cat7_prep.pkl','rb')); A6=prep['A']; sym=pickle.load(open(SC+'cat7_sym.pkl','rb'))
S5=np.load(SC+'stab5.npy'); L=ProjectionLevels([None,None,level(2,S2),level(3,S3),level(4,S4),level(5,S5)])
info=sym[rep]; eps,nm,b=info['eps'],info['nm'],info['beta']
Up,sg=clifford_to_Zlast(nm); Ap,Bp,beta=slices(A6,6,Up,eps,sg)
idx=[i for i,_ in info['reps5']][ci::nc]
t0=time.time(); r='none'
if L.subspaces_using(5,Ap,3,idx): r='<=3'
elif L.subspaces_using(5,Ap,4,idx): r='<=4'
print(f"{rep} chunk {ci}/{nc} ({len(idx)} projectors): {r}  ({time.time()-t0:.0f}s)",flush=True)
