"""Exact rank (<=4 or >=5) of the 5-qubit projection A' of cat_7 for one representative, with the projector
representatives split over forked workers sharing one copy of the 5-qubit level (copy-on-write).
args: rep nworkers"""
import sys, os, pickle, time, numpy as np, multiprocessing as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, S2, S3, S4, clifford_to_Zlast, slices
from stabrank.stabrank_core import ProjectionLevels
from cpp_levels import level
rep,nw=sys.argv[1],int(sys.argv[2])
prep=pickle.load(open(SC+'cat7_prep.pkl','rb')); A6=prep['A']; sym=pickle.load(open(SC+'cat7_sym.pkl','rb'))
S5=np.load(SC+'stab5.npy'); L=ProjectionLevels([None,None,level(2,S2),level(3,S3),level(4,S4),level(5,S5)]); del S5
info=sym[rep]; eps,nm,b=info['eps'],info['nm'],info['beta']
Up,sg=clifford_to_Zlast(nm); Ap,Bp,beta=slices(A6,6,Up,eps,sg)
idx=[i for i,_ in info['reps5']]
def work(args):
    m,chunk=args; t0=time.time()
    W=L.subspaces_using(5,Ap,m,chunk); return m,len(chunk),len(W),time.time()-t0
if __name__=='__main__':
    print(f"{rep}: {len(idx)} projector representatives, {nw} workers",flush=True)
    if L.subspaces(5,Ap,1): print(f"{rep}: rank 1"); sys.exit()
    if L.spanning_pairs(5,Ap): print(f"{rep}: rank 2"); sys.exit()
    for m in (3,4):
        chunks=[idx[i::nw] for i in range(nw)]
        with mp.get_context('fork').Pool(nw) as pool:
            res=pool.map(work,[(m,c) for c in chunks])
        tot=sum(r[2] for r in res); print(f"{rep}: m={m}: {tot} subspaces over {len(idx)} projectors, chunk times {[int(r[3]) for r in res]}s",flush=True)
        if tot: print(f"{rep}: chi(A') = {m}",flush=True); sys.exit()
    print(f"{rep}: chi(A') = >=5",flush=True)
