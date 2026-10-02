"""Export forbidden-Pauli tables for stabrank's annealer from the class computations.

Convention: a class is labelled by the *projector* (Q, eps); it kills terms s with
Q s = -eps s.  If chi(Pi_{eps Q} T^n) >= r, the term-side signed Pauli (Q, -eps)
is forbidden for rank-r searches.  Run from the stabrank folder:
    uv run python ../attacks/round10-nonpauli/export_forbidden.py
"""
import sys, os, glob, pickle, itertools
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
from rank4lib import SC, X, S, P1
from stabrank import pauli_filter as pf

C=X@S.conj().T
def ident1(M):
    for c,P in P1.items():
        if np.allclose(M,P): return c,1
        if np.allclose(M,-P): return c,-1
    raise ValueError
actC={c:ident1(C@P1[c]@C.conj().T) for c in 'IXYZ'}
actK={c:ident1(S@P1[c].conj()@S.conj().T) for c in 'IXYZ'}
def orbit(nm,eps):
    n=len(nm)
    def gens(x):
        s,e=x
        for i in range(n):
            c2,s2=actC[s[i]]; yield s[:i]+c2+s[i+1:], e*s2
        for i in range(n-1):
            l=list(s); l[i],l[i+1]=l[i+1],l[i]; yield ''.join(l),e
        out='';s2=e
        for c in s:
            c2,sg=actK[c]; out+=c2; s2*=sg
        yield out,s2
    orb={(nm,eps)}; fr=[(nm,eps)]
    while fr:
        x=fr.pop()
        for y in gens(x):
            if y not in orb: orb.add(y); fr.append(y)
    return orb
def table_from_expensive(n,expensive):
    """expensive: iterable of projector classes (Q,eps); returns term-side table"""
    entries=set()
    for nm,eps in expensive:
        for q,e in orbit(nm,eps): entries.add((q,-e))
    return pf.build_table(n,2,sorted(entries)), entries
# ---- n=4, rank 4: projected rank >= 4 (None) plus IIIZ (rank 3 but lifts to nothing) ----
reps4,res4,_=pickle.load(open(SC+'t4_step1.pkl','rb'))
exp4=[k for k,(r,_,_) in res4.items() if r is None]+[('IIIZ',1)]
t4,e4=table_from_expensive(4,exp4)
np.save(HERE+'/tables/forbidden_T4_rank4.npy',t4); print(f"T^4 rank-4 search: {len(e4)} forbidden signed Paulis from classes {exp4}")
# ---- n=5, rank 4: every class with projected rank >= 4 (all except the five rank-3 classes) ----
out5=pickle.load(open(SC+'t5_step1.pkl','rb'))
exp5r4=[k for k,v in out5.items() if not v['W3']]
t5r4,e=table_from_expensive(5,exp5r4)
np.save(HERE+'/tables/forbidden_T5_rank4.npy',t5r4); print(f"T^5 rank-4 search: {len(e)} forbidden signed Paulis ({len(exp5r4)} classes)")
# ---- n=5, rank 5: classes proven to have projected rank >= 5 by stage 3 (no 4-dim subspace) ----
exp5r5=[]
for f in glob.glob(SC+'t5_step3_*.pkl'):
    hist,Ws=pickle.load(open(f,'rb'))
    base=os.path.basename(f)[len('t5_step3_'):-4]; nm,eps=base.rsplit('_',1); eps=int(eps)
    if not Ws: exp5r5.append((nm,eps))
t5r5,e=table_from_expensive(5,exp5r5) if exp5r5 else (pf.empty_table(5,2),set())
np.save(HERE+'/tables/forbidden_T5_rank5.npy',t5r5); print(f"T^5 rank-5 search: {len(e)} forbidden signed Paulis from {len(exp5r5)} expensive classes so far: {exp5r5}")
# ---- n=6, rank 5: weight-one (chi(T^5)>=5) plus padded n=5 expensive classes ----
t6=pf.weight_one_table(6,2)
if exp5r5: t6|=pf.pad_table(t5r5,5,6,2)
np.save(HERE+'/tables/forbidden_T6_rank5.npy',t6); print(f"T^6 rank-5 search: {int(t6.sum())} forbidden signed Paulis (weight-one + padded)")
# sanity: the 124-state vocabulary of T^4 must pass the T^4 table
closed,orbits,decs=pickle.load(open(SC+'t4_final.pkl','rb'))
S4=np.load(SC+'stab4.npy'); vocab=sorted(set().union(*closed))
bad=sum(1 for i in vocab if not pf.is_allowed(S4[i],4,2,t4))
print(f"sanity: {len(vocab)} vocabulary states of T^4, {bad} rejected by the rank-4 table (must be 0)")
allrej=sum(1 for i in range(0,len(S4),37) if not pf.is_allowed(S4[i],4,2,t4))
print(f"          fraction of all 4-qubit stabilizer states rejected: {allrej/len(range(0,len(S4),37)):.3f}")
