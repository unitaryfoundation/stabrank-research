# n=5, stage 1: symmetry classes of signed Paulis, projected 4-qubit targets A_Q, their rank data and all 3-dim stabilizer-spanned subspaces containing them.
import numpy as np, itertools, time, pickle, sys
from rank4lib import *
n=5; T5=kron(T,T,T,T,T)
# single-qubit actions of the generators on signed Paulis
C=X@S.conj().T
def ident1(M):
    for c,P in P1.items():
        if np.allclose(M,P): return c,1
        if np.allclose(M,-P): return c,-1
    raise ValueError
actC={c:ident1(C@P1[c]@C.conj().T) for c in 'IXYZ'}
actK={c:ident1(S@P1[c].conj()@S.conj().T) for c in 'IXYZ'}
def act_local(table,i,nm,eps):
    c,s=table[nm[i]]; return nm[:i]+c+nm[i+1:], eps*s
def act_K(nm,eps):
    out='';s=eps
    for c in nm:
        c2,s2=actK[c]; out+=c2; s*=s2
    return out,s
def act_perm(i,nm,eps):
    l=list(nm); l[i],l[i+1]=l[i+1],l[i]; return ''.join(l),eps
gens=[lambda nm,e,i=i:act_local(actC,i,nm,e) for i in range(n)]+[lambda nm,e,i=i:act_perm(i,nm,e) for i in range(n-1)]+[act_K]
names=[''.join(t) for t in itertools.product('IXYZ',repeat=n)][1:]
seen=set(); reps=[]
for nm in names:
    for eps in (1,-1):
        if (nm,eps) in seen: continue
        orb={(nm,eps)}; fr=[(nm,eps)]
        while fr:
            x=fr.pop()
            for g in gens:
                y=g(*x)
                if y not in orb: orb.add(y); fr.append(y)
        seen|=orb; reps.append(((nm,eps),len(orb)))
print("n=5 signed-Pauli classes:",len(reps),flush=True)
print(reps,flush=True)
out={}
for (nm,eps),osz in reps:
    t0=time.time()
    U,sigma=clifford_to_Zlast(nm)
    A,B,beta=slices(T5,5,U,eps,sigma)
    An=A/np.linalg.norm(A)
    r1=canon(An) in D4
    p2=spanning_pairs_general(A,S4)
    Ws=W3_containing(A)
    out[(nm,eps)]=dict(osz=osz,U=U,sigma=sigma,beta=beta,A=A,B=B,rank1=r1,pairs=p2,W3=Ws)
    print(f"Q={nm} eps={eps:+d} orbit {osz:3d}: ||A||^2={np.linalg.norm(A)**2:.3f} rank1={r1} rank2-pairs={len(p2)} 3dim-W={len(Ws)}  ({time.time()-t0:.0f}s)",flush=True)
    pickle.dump(out,open(SC+'t5_step1.pkl','wb'))
cheap=[k for k,v in out.items() if v['rank1'] or v['pairs'] or v['W3']]
print("classes with chi(A_Q)<=3 (cheap for rank 4):",cheap,flush=True)
