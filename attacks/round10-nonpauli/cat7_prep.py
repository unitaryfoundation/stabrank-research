"""cat_7 in the 6-qubit picture and the orbits of signed 6-qubit Paulis under its symmetry group."""
import sys, os, pickle, itertools, time, numpy as np, stim
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, T, kron, clifford_to_Zlast, slices, X, S, I, pstr_mat
n=7; T7=kron(*([T]*n))
U7,sigma=clifford_to_Zlast('Z'*n); eps=1; beta=0 if eps*sigma==1 else 1
A,B,_=slices(T7,n,U7,eps,sigma)
print(f"cat_7: ||A||^2={np.linalg.norm(A)**2:.4f} (should be 1/2), beta={beta}",flush=True)
C=X@S.conj().T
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
gens=[('u',perm(i,i+1)) for i in range(n-1)]+[('u',local(C,i)@local(C,i+1)) for i in range(n-1)]+[('a',local(S,0)@np.eye(2**n))]
for i in range(1,n): gens[-1]=('a',gens[-1][1]@local(S,i))
def to6(g):
    """transport a 7-qubit (anti)unitary commuting with Z^7 to its 6-qubit block on the beta slice"""
    kind,M=g; Mp=U7@M@U7.conj().T
    Mp=Mp.reshape(64,2,64,2)
    assert np.allclose(Mp[:,beta,:,1-beta],0) and np.allclose(Mp[:,1-beta,:,beta],0)
    return kind,np.ascontiguousarray(Mp[:,beta,:,beta])
gens6=[to6(g) for g in gens]
for kind,M in gens6:
    img=M@(A.conj() if kind=='a' else A); assert abs(abs(img.conj()@A)-np.linalg.norm(A)**2)<1e-9, "generator does not fix A"
tabs=[(kind,stim.Tableau.from_unitary_matrix(M,endian='big')) for kind,M in gens6]
def act(kind,tab,ps):
    if kind=='a':
        ny=sum(1 for c in str(ps) if c=='Y'); ps=ps*(-1 if ny%2 else 1) if False else ps
        ps=stim.PauliString(str(ps)); 
        if ny%2: ps=-ps
    return tab(ps)
names=[''.join(t) for t in itertools.product('_XYZ',repeat=6)][1:]
allp=[stim.PauliString(('+' if s>0 else '-')+nm) for nm in names for s in (1,-1)]
key=lambda ps: str(ps)
seen=set(); reps=[]; t0=time.time()
for ps in allp:
    if key(ps) in seen: continue
    orb={key(ps)}; fr=[ps]
    while fr:
        x=fr.pop()
        for kind,tab in tabs:
            y=act(kind,tab,x); ky=key(y)
            if ky not in orb: orb.add(ky); fr.append(y)
    seen|=orb; reps.append((key(ps),len(orb)))
print(f"signed 6-qubit Paulis: {len(allp)}; orbits under Sym(cat_7): {len(reps)}  ({time.time()-t0:.1f}s)",flush=True)
print(sorted(reps,key=lambda r:-r[1])[:12],flush=True)
pickle.dump(dict(A=A,B=B,U7=U7,beta=beta,reps=reps),open(SC+'cat7_prep.pkl','wb'))
