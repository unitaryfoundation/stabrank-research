"""Orbits of signed 7-qubit Paulis under Sym(T^7) = <C_i, S_7, K>, with weights; which are settled for chi(T^7)>=7."""
import itertools, numpy as np, stim, time, pickle, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, X, S, I
n=7; C=X@S.conj().T
def ident1(M):
    for c,P in {'I':I,'X':X,'Y':np.array([[0,-1j],[1j,0]]),'Z':np.diag([1.,-1.])}.items():
        if np.allclose(M,P): return c,1
        if np.allclose(M,-P): return c,-1
actC={c:ident1(C@P@C.conj().T) for c,P in {'I':I,'X':X,'Y':np.array([[0,-1j],[1j,0]]),'Z':np.diag([1.,-1.])}.items()}
actK={c:ident1(S@P.conj()@S.conj().T) for c,P in {'I':I,'X':X,'Y':np.array([[0,-1j],[1j,0]]),'Z':np.diag([1.,-1.])}.items()}
def gens(nm,e):
    for i in range(n):
        c2,s2=actC[nm[i]]; yield nm[:i]+c2+nm[i+1:], e*s2
    for i in range(n-1):
        l=list(nm); l[i],l[i+1]=l[i+1],l[i]; yield ''.join(l),e
    out='';s2=e
    for c in nm:
        c2,sg=actK[c]; out+=c2; s2*=sg
    yield out,s2
names=[''.join(t) for t in itertools.product('IXYZ',repeat=n)][1:]
seen=set(); reps=[]; t0=time.time()
for nm in names:
    for e in (1,-1):
        if (nm,e) in seen: continue
        orb={(nm,e)}; fr=[(nm,e)]
        while fr:
            x=fr.pop()
            for y in gens(*x):
                if y not in orb: orb.add(y); fr.append(y)
        seen|=orb; reps.append((nm,e,len(orb)))
print(f"signed 7-qubit Paulis: {len(names)*2}; classes under Sym(T^7): {len(reps)}  ({time.time()-t0:.0f}s)")
byw={}
for nm,e,sz in reps: byw.setdefault(sum(c!='I' for c in nm),[]).append((nm,e,sz))
for w in sorted(byw):
    status='settled (>=6 via chi(T^%d)=%d)'%(7-w,{6:6,5:6}[7-w]) if w<=2 else ('cat class: chi(cat_7)=6, settled' if w==7 and any(nm=='ZZZZZZZ' for nm,_,_ in byw[w]) else 'open')
    print(f"weight {w}: {len(byw[w])} classes  {[ (nm,e) for nm,e,_ in byw[w]]}  -> {status if w!=7 else 'ZZZZZZZ settled (=6); others open'}")
pickle.dump(reps,open(SC+'t7_classes.pkl','wb'))
