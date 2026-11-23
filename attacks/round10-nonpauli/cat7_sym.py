"""For each 6-qubit orbit representative (Q',eps') of cat_7: Schreier generators of its stabilizer in
Sym(cat_7), transported to the 5-qubit picture of A' = beta'-slice of U' A, and the resulting orbit
representatives among the 1022 signed 5-qubit Paulis (as level-5 projector indices)."""
import sys, os, pickle, itertools, time, numpy as np, stim
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rank4lib import SC, T, kron, clifford_to_Zlast, slices, X, S, I
prep=pickle.load(open(SC+'cat7_prep.pkl','rb')); A6,U7,beta7=prep['A'],prep['U7'],prep['beta']
n=7; C=X@S.conj().T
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
gens7=[('u',perm(i,i+1)) for i in range(n-1)]+[('u',local(C,i)@local(C,i+1)) for i in range(n-1)]+[('a',Sall)]
def to6(kind,M):
    Mp=(U7@M@U7.conj().T).reshape(64,2,64,2); return kind,np.ascontiguousarray(Mp[:,beta7,:,beta7])
gens6=[to6(*g) for g in gens7]
def act6(kind,M,ps):
    tab=stim.Tableau.from_unitary_matrix(M,endian='big')
    if kind=='a':
        ny=str(ps).count('Y'); ps=stim.PauliString(str(ps)); 
        if ny%2: ps=-ps
    return tab(ps)
tabs6=[(k,stim.Tableau.from_unitary_matrix(M,endian='big'),M) for k,M in gens6]
def apply6(kind,tab,ps):
    if kind=='a':
        ny=str(ps).count('Y'); ps=stim.PauliString(str(ps))
        if ny%2: ps=-ps
    return tab(ps)
def compose(g1,g2):   # (M1,c1) o (M2,c2): x -> M1 conj^{c1}(M2 conj^{c2}(x))
    M1,c1=g1; M2,c2=g2
    return (M1@(M2.conj() if c1 else M2), c1^c2)
def inverse(g):
    M,c=g; Mi=M.conj().T
    return (Mi.conj() if c else Mi, c)   # (M conj)^{-1} = conj M^{-1} = (conj(M^{-1})) conj
names5=[''.join(t) for t in itertools.product('IXYZ',repeat=5)][1:]
proj_index={}   # (name, eps) -> level-5 projector index in cpp_levels order
q=0
for nm in names5:
    for e in (1,-1): proj_index[(nm,e)]=q; q+=1
rng=np.random.default_rng(1); results={}
for rep,osz in prep['reps']:
    t0=time.time()
    P0=stim.PauliString(rep)
    # orbit with transversal
    trans={str(P0):(np.eye(64,dtype=complex),0)}; fr=[P0]; edges=[]
    while fr:
        x=fr.pop(); gx=trans[str(x)]
        for kind,tab,M in tabs6:
            y=apply6(kind,tab,x); ky=str(y)
            if ky not in trans: trans[ky]=compose((M,kind=='a'),gx); fr.append(y)
            else: edges.append((str(x),(M,kind=='a'),ky))
    assert len(trans)==osz
    # Schreier generators t_y^{-1} g t_x (a random subset suffices for a valid, if possibly finer, orbit partition)
    if len(edges)>400: edges=[edges[i] for i in rng.choice(len(edges),400,replace=False)]
    stab=[compose(inverse(trans[ky]),compose(g,trans[kx])) for kx,g,ky in edges]
    # transport to the 5-qubit picture of this representative
    eps=1 if rep[0]=='+' else -1; nm6=rep[1:].replace('_','I'); Up,sg=clifford_to_Zlast(nm6); b=0 if eps*sg==1 else 1
    tabs5=[]
    for M,c in stab:
        Mp=(Up@M@Up.conj().T).reshape(32,2,32,2)
        if not (np.allclose(Mp[:,b,:,1-b],0,atol=1e-8) and np.allclose(Mp[:,1-b,:,b],0,atol=1e-8)): continue
        M5=np.ascontiguousarray(Mp[:,b,:,b])
        if not np.allclose(M5@M5.conj().T,np.eye(32),atol=1e-8): continue
        try: tabs5.append((c,stim.Tableau.from_unitary_matrix(M5,endian='big')))
        except Exception: pass
    # orbits of signed 5-qubit Paulis
    seen=set(); reps5=[]
    for nm in names5:
        for e in (1,-1):
            ps=stim.PauliString(('+' if e>0 else '-')+nm.replace('I','_'))
            if str(ps) in seen: continue
            orb={str(ps)}; fr=[ps]
            while fr:
                x=fr.pop()
                for c,tab in tabs5:
                    y=apply6('a' if c else 'u',tab,x); ky=str(y)
                    if ky not in orb: orb.add(ky); fr.append(y)
            seen|=orb; reps5.append((proj_index[(nm,e)],len(orb)))
    results[rep]=dict(eps=eps,nm=nm6,beta=b,reps5=reps5,n_stab_gens=len(tabs5))
    print(f"{rep} (orbit {osz}): {len(tabs5)} transported stabilizer generators, 5-qubit projector orbits: {len(reps5)}  ({time.time()-t0:.0f}s)",flush=True)
pickle.dump(results,open(SC+'cat7_sym.pkl','wb'))
