"""Does cat_7 have a rank-4 stabilizer decomposition? k=1 lift at the 6-qubit level over the representatives
whose 5-qubit projection has rank 3: 3-dim subspaces containing A' (C++ level 5), ray bases, 129 fibre
elements per ray pruned by the cheap-Pauli table for rank 4, residual must be a 5-qubit stabilizer ray.
Run from stabrank/: uv run --with stim python ../attacks/round10-nonpauli/cat7_rank4.py"""
import sys, os, glob, pickle, itertools, time, numpy as np, stim
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, S2, S3, S4, clifford_to_Zlast, slices, unslice, canon
from stabrank.stabrank_core import ProjectionLevels, StabilizerDictionary, lift_one_kill
from stabrank import pauli_filter as pf
from cpp_levels import level
prep=pickle.load(open(SC+'cat7_prep.pkl','rb')); A6,B6=prep['A'],prep['B']
sym=pickle.load(open(SC+'cat7_sym.pkl','rb'))
ranks={}
for f in glob.glob(SC+'cat7_exact*.pkl'): ranks.update(pickle.load(open(f,'rb')))
print("exact ranks of 5-qubit projections:",ranks,flush=True)
print("known ranks:",len(ranks),"of 12; unknown classes are treated as cheap (conservative)")
S5=np.load(SC+'stab5.npy'); L=ProjectionLevels([None,None,level(2,S2),level(3,S3),level(4,S4),level(5,S5)])
dict5=StabilizerDictionary(np.ascontiguousarray(S5)); print("dict5 built",flush=True)
D5={canon(s):i for i,s in enumerate(S5)}
# ---- cheap-Pauli table for rank 4 (6-qubit, term side): forbid every class with chi(A')>=4, expanded to orbits ----
# rebuild the symmetry action to expand orbits (as in cat7_prep.py)
from rank4lib import X, S, I, T, kron
n=7; C=X@S.conj().T; U7=prep['U7']; beta7=prep['beta']
def local(U,i):
    ops=[I]*n; ops[i]=U; M=np.array([[1.+0j]])
    for o in ops: M=np.kron(M,o)
    return M
def perm(i,j):
    M=np.zeros((2**n,2**n))
    for x in range(2**n):
        bits=[(x>>(n-1-k))&1 for k in range(n)]; bits[i],bits[j]=bits[j],bits[i]
        M[sum(b<<(n-1-k) for k,b in enumerate(bits)),x]=1
    return M
Sall=np.eye(2**n,dtype=complex)
for i in range(n): Sall=Sall@local(S,i)
gens=[('u',perm(i,i+1)) for i in range(n-1)]+[('u',local(C,i)@local(C,i+1)) for i in range(n-1)]+[('a',Sall)]
tabs=[]
for kind,M in gens:
    Mp=(U7@M@U7.conj().T).reshape(64,2,64,2); tabs.append((kind,stim.Tableau.from_unitary_matrix(np.ascontiguousarray(Mp[:,beta7,:,beta7]),endian='big')))
def apply(kind,tab,ps):
    if kind=='a':
        ny=str(ps).count('Y'); ps=stim.PauliString(str(ps))
        if ny%2: ps=-ps
    return tab(ps)
def orbit(rep):
    P0=stim.PauliString(rep); orb={str(P0)}; fr=[P0]
    while fr:
        x=fr.pop()
        for kind,tab in tabs:
            y=apply(kind,tab,x); ky=str(y)
            if ky not in orb: orb.add(ky); fr.append(y)
    return orb
expensive=[rep for rep,r in ranks.items() if r is None or r>=4]
entries=set()
for rep in expensive:
    for s in orbit(rep):
        eps=1 if s[0]=='+' else -1; entries.add((s[1:].replace('_','I'),-eps))   # projector (Q,eps) -> term-side (Q,-eps)
tbl6=pf.build_table(6,2,sorted(entries)); print(f"rank-4 table: {len(entries)} forbidden signed 6-qubit Paulis from {len(expensive)} expensive classes",flush=True)
def fibre5(i):
    t=S5[i]; seen={}; out=[np.zeros(32,dtype=complex)]
    for a in range(32):
        for b in range(32):
            v=np.array([((-1)**bin(b&(y^a)).count('1'))*t[y^a] for y in range(32)])
            k=canon(v)
            if k not in seen: seen[k]=v/np.linalg.norm(v)
    assert len(seen)==32
    for lam in (1,1j,-1,-1j):
        for u in seen.values(): out.append(lam*u)
    return np.array(out)
found=[]
for rep,r in ranks.items():
    if r!=3: continue
    info=sym[rep]; eps,nm,b=info['eps'],info['nm'],info['beta']
    Up,sg=clifford_to_Zlast(nm); Ap,Bp,beta=slices(A6,6,Up,eps,sg)
    t0=time.time(); W3=L.subspaces(5,Ap,3); nb=0; nprod=0; nraw=0
    for W in W3:
        for basis in itertools.combinations(W,3):
            M=np.stack([S5[j] for j in basis],1)
            if np.linalg.matrix_rank(M,tol=1e-8)<3: continue
            d=np.linalg.lstsq(M,Ap,rcond=None)[0]
            if np.linalg.norm(M@d-Ap)>1e-8 or np.any(np.abs(d)<1e-7): continue
            nb+=1; fibs=[]
            for j in basis:
                F=fibre5(j); ok=np.array([pf.is_allowed(unslice(S5[j],f_,6,Up,beta),6,2,tbl6) for f_ in F]); fibs.append(np.ascontiguousarray(F[ok]))
            nraw+=129**3; nprod+=int(np.prod([len(F) for F in fibs]))
            if any(len(F)==0 for F in fibs): continue
            for idx,s1 in lift_one_kill(np.ascontiguousarray(Bp),np.ascontiguousarray(d),fibs,dict5):
                terms=[unslice(S5[j],fibs[q][idx[q]],6,Up,beta) for q,j in enumerate(basis)]+[unslice(np.zeros(32),S5[s1],6,Up,beta)]
                Mt=np.stack(terms,1); c,_,rk,_=np.linalg.lstsq(Mt,A6,rcond=None); ok=rk==4 and np.linalg.norm(Mt@c-A6)<1e-7
                found.append((rep,basis,idx,s1,ok)); print(f"  HIT {rep} basis {basis} fibres {idx} killed {s1} verified={ok}",flush=True)
    print(f"{rep}: {len(W3)} 3-dim subspaces, {nb} bases, fibre product {nprod:.3g} of {nraw:.3g}, hits {sum(1 for h in found if h[0]==rep)}  ({time.time()-t0:.0f}s)",flush=True)
pickle.dump(found,open(SC+'cat7_rank4.pkl','wb'))
print("rank-4 decompositions of cat_7 found:",sum(1 for h in found if h[4]),flush=True)
