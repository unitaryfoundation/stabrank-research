import numpy as np, itertools, math

def all_subspaces(n):
    """all linear subspaces of F2^n as (basis rows list) -- via RREF enumeration"""
    subs=set()
    # enumerate all sets of vectors? use RREF: enumerate matrices in RREF
    res=[]
    for k in range(n+1):
        for pivots in itertools.combinations(range(n),k):
            # free entries: for row i, columns j>pivot_i not in pivots
            free=[(i,j) for i in range(k) for j in range(pivots[i]+1,n) if j not in pivots]
            for bits in itertools.product([0,1],repeat=len(free)):
                M=np.zeros((k,n),dtype=int)
                for i,p in enumerate(pivots): M[i,p]=1
                for (i,j),b in zip(free,bits): M[i,j]=b
                res.append(M)
    return res

def span_points(M,n):
    k=M.shape[0]
    pts=[]
    for c in itertools.product([0,1],repeat=k):
        v=np.array(c,dtype=int)@M %2 if k>0 else np.zeros(n,dtype=int)
        pts.append(v)
    return pts

def idx(v): return int(''.join(map(str,v)),2)

def stabilizer_states(n):
    """return array of shape (N, 2^n) complex, all stabilizer states up to global phase (normalised), as 1_A i^q"""
    states=[]
    seen=set()
    for M in all_subspaces(n):
        k=M.shape[0]
        # coset representatives
        pts=span_points(M,n)
        ptidx=set(idx(p) for p in pts)
        reps=[]
        covered=set()
        for p in range(2**n):
            if p in covered: continue
            reps.append(p)
            pv=np.array(list(map(int,format(p,'0%db'%n))),dtype=int)
            for q in pts: covered.add(idx((pv+q)%2))
        coords=list(itertools.product([0,1],repeat=k))
        for rep in reps:
            pv=np.array(list(map(int,format(rep,'0%db'%n))),dtype=int)
            positions=[idx((pv+ (np.array(c,dtype=int)@M%2 if k>0 else 0))%2) for c in coords]
            for ell in itertools.product(range(4),repeat=k):
                for b in itertools.product([0,1],repeat=k*(k-1)//2):
                    v=np.zeros(2**n,dtype=complex)
                    for c,pos in zip(coords,positions):
                        y=np.array(c)
                        q=sum(ell[i]*y[i] for i in range(k))
                        t=0
                        for (i,j) in itertools.combinations(range(k),2):
                            q+=2*b[t]*y[i]*y[j]; t+=1
                        v[pos]=1j**(q%4)
                    v/=np.linalg.norm(v)
                    # canonical phase: first nonzero entry -> 1
                    nz=np.flatnonzero(np.abs(v)>1e-9)[0]
                    v=v/ (v[nz]/abs(v[nz]))
                    key=tuple(np.round(v,6))
                    if key in seen: continue
                    seen.add(key); states.append(v)
    return np.array(states)

def count_formula(n):
    return 2**n*math.prod(2**k+1 for k in range(1,n+1))

for n in [1,2,3,4]:
    S=stabilizer_states(n)
    print("n=%d: enumerated %d stabilizer states, formula %d"%(n,len(S),count_formula(n)))
    np.save('/private/tmp/claude-501/-Users-farrokhlabib-Documents-github-analytic-rank/a0fdd138-3c5a-4081-8338-86f29236c486/scratchpad/stab%d.npy'%n,S)
