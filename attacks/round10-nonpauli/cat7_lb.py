"""Lower bound for chi(cat_7): for each orbit representative (Q',eps') of signed 6-qubit Paulis,
A' = 5-qubit projection of A; certify chi(A') >= 5 by checking that every 4-qubit projection A'' of A'
has rank >= 4 (no 3-dim stabilizer-spanned subspace). If all representatives certify, chi(cat_7) >= 6.
Run from stabrank/: uv run python ../attacks/round10-nonpauli/cat7_lb.py"""
import sys, os, pickle, itertools, time, numpy as np, multiprocessing as mp
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, clifford_to_Zlast, slices
prep=pickle.load(open(SC+'cat7_prep.pkl','rb')); A6=prep['A']
names5=[''.join(t) for t in itertools.product('IXYZ',repeat=5)][1:]
def work(rep):
    from cpp_levels import build
    L=build()
    s,orb=rep; eps=1 if s[0]=='+' else -1; nm=s[1:].replace('_','I')
    U,sigma=clifford_to_Zlast(nm); Ap,Bp,beta=slices(A6,6,U,eps,sigma)
    t0=time.time(); worst=99; bad=[]; hist={}
    if np.linalg.norm(Ap)<1e-12: return rep,'zero projection',0,{},0.0
    for nm2 in names5:
        U2,sg2=clifford_to_Zlast(nm2)
        for e2 in (1,-1):
            A2,_,_=slices(Ap,5,U2,e2,sg2)
            if np.linalg.norm(A2)<1e-12: hist['zero']=hist.get('zero',0)+1; continue
            r=None
            if L.subspaces(4,A2,1): r=1
            elif L.spanning_pairs(4,A2): r=2
            elif L.subspaces(4,A2,3): r=3
            hist[r]=hist.get(r,0)+1
            if r is not None: worst=min(worst,r); bad.append((nm2,e2,r))
    lb=1+min(worst,4)   # chi(A') >= 1 + min rank of projections (rank>=4 when no 3-dim subspace)
    return rep,f"LB(A')>={lb}",worst,hist,time.time()-t0
if __name__=='__main__':
    reps=prep['reps']; print(f"{len(reps)} representatives",flush=True)
    with mp.get_context('fork').Pool(int(sys.argv[1]) if len(sys.argv)>1 else 6) as pool:
        res=[]
        for rep,msg,worst,hist,dt in pool.imap_unordered(work,reps):
            res.append((rep,msg,worst,hist)); print(f"{rep[0]} (orbit {rep[1]}): {msg}; min projected rank {'>=4' if worst==99 else worst}; hist {hist}  ({dt:.0f}s)",flush=True)
    pickle.dump(res,open(SC+'cat7_lb.pkl','wb'))
    lbs=[int(m.split('>=')[1]) for _,m,_,_ in res if '>=' in m]
    print("chi(cat_7) >= 1 + min over representatives =", 1+min(lbs) if lbs else '?', flush=True)
