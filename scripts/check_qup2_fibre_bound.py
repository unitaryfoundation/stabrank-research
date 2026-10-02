"""Run: uv run --with numpy python scripts/check_qup2_fibre_bound.py n s [seed]
Check (Lemma 3 of attacks/round2/15-qup2-theorem.md): for s quadratic phases i^{a_j}, every nonempty fibre of R=(a_j-a_1)_j has size >= 2^{n-l'-2d},
d = F2-dim of span of bilinear forms D_j-D_1, l' = dim of span of linear parts of rank-0 Z4-combinations."""
import itertools, sys
import numpy as np
rng = np.random.default_rng(int(sys.argv[3]) if len(sys.argv) > 3 else 0)
n, s, trials = int(sys.argv[1]), int(sys.argv[2]), 300
X = np.array(list(itertools.product([0,1], repeat=n)), dtype=np.int64)
def rand_phase():
    m = rng.integers(0,4,size=n); q = np.triu(rng.integers(0,2,size=(n,n)),1)
    a = (X@m + 2*np.einsum('xi,ij,xj->x', X, q, X)) % 4
    return a
def bilin(a):  # symmetric form over F2 from Z4-valued a with a(0)=0
    B = np.zeros((n,n), dtype=np.int64)
    ei = np.eye(n, dtype=np.int64)
    idx = lambda v: int(''.join(map(str,v)),2)
    for i in range(n):
        for j in range(n):
            v = (ei[i]+ei[j])%2
            B[i,j] = ((a[idx(v)] - a[idx(ei[i])] - a[idx(ei[j])]) % 4)//2
    return B
def rank_f2(M):
    M = M.copy()%2; r=0; rows,cols = M.shape
    for c in range(cols):
        p = [i for i in range(r,rows) if M[i,c]]
        if not p: continue
        M[[r,p[0]]] = M[[p[0],r]]
        for i in range(rows):
            if i!=r and M[i,c]: M[i]^=M[r]
        r+=1
        if r==rows: break
    return r
def nullspace_f2(M):
    # returns basis of {v: vM=0}? we need kernel of map a -> sum a_j D_j : compute left kernel of matrix rows=D_j flattened
    rows, cols = M.shape
    A = np.concatenate([M%2, np.eye(rows,dtype=np.int64)],axis=1); r=0
    for c in range(cols):
        p=[i for i in range(r,rows) if A[i,c]]
        if not p: continue
        A[[r,p[0]]]=A[[p[0],r]]
        for i in range(rows):
            if i!=r and A[i,c]: A[i]^=A[r]
        r+=1
    return A[r:,cols:]
worst = np.inf
for t in range(trials):
    a = [rand_phase() for _ in range(s)]
    R = np.stack([(a[j]-a[0])%4 for j in range(1,s)],axis=1)  # (2^n, s-1)
    D = [bilin(R[:,j]) for j in range(s-1)]
    Dflat = np.array([B[np.triu_indices(n)] for B in D])
    d = rank_f2(Dflat)
    K = nullspace_f2(Dflat)  # F2 kernel vectors abar
    gens = [k.astype(np.int64) for k in K] + [2*np.eye(s-1,dtype=np.int64)[j] for j in range(s-1)]
    lams = []
    for g in gens:
        f = (R@g)%4; f0 = f[0]; h = (f-f0)%4
        assert np.all(h%2==0), "not affine"
        lam = h//2  # F2-valued linear function values
        lams.append(np.array([lam[1<<(n-1-i)] for i in range(n)]))
    lp = rank_f2(np.array(lams)) if lams else 0
    codes = R@(4**np.arange(s-1))
    _, cnt = np.unique(codes, return_counts=True)
    minfib = cnt.min()
    bound = 2**max(n-lp-2*d,0)
    ratio = minfib/bound; worst=min(worst,ratio)
    if minfib < bound:
        print("VIOLATION", n,s,d,lp,minfib,bound); break
print(f"n={n} s={s}: ok, min over trials of minfibre/bound = {worst}")
