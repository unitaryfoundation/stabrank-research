"""Is the r(n) family condition invariant under SIMULTANEOUS CONGRUENCE
M_i -> h M_i h^T for h in GL_n(F2)?

If yes, diagonal patterns need only be classified up to GL_n (which acts on
diagonals linearly, since diag(hMh^T) = h diag(M) over F2), not up to S_n.
"""
import random, itertools

def det_f2(rows,n):
    r=list(rows)
    for c in range(n):
        piv=-1
        for i in range(c,n):
            if (r[i]>>c)&1: piv=i;break
        if piv<0: return 0
        r[c],r[piv]=r[piv],r[c]
        for i in range(n):
            if i!=c and ((r[i]>>c)&1): r[i]^=r[c]
    return 1

def is_family(fam,n):
    for x in range(1<<n):
        t=0
        for rows in fam:
            t^=det_f2([rows[v]^(((x>>v)&1)<<v) for v in range(n)],n)
        if t!=1: return False
    return True

def matmul(A,B,n):   # rows as bitmasks, A*B
    out=[]
    for i in range(n):
        acc=0
        for k in range(n):
            if (A[i]>>k)&1: acc^=B[k]
        out.append(acc)
    return out

def transpose(A,n):
    return [sum(((A[j]>>i)&1)<<j for j in range(n)) for i in range(n)]

def rand_gl(n,rng):
    while True:
        A=[rng.getrandbits(n) for _ in range(n)]
        # rank check
        r=list(A); rank=0
        for c in range(n):
            piv=-1
            for i in range(rank,n):
                if (r[i]>>c)&1: piv=i;break
            if piv<0: continue
            r[rank],r[piv]=r[piv],r[rank]
            for i in range(n):
                if i!=rank and ((r[i]>>c)&1): r[i]^=r[rank]
            rank+=1
        if rank==n: return A

def sym_from_mask(n,edges,emask,d):
    rows=[0]*n
    for e,(a,b) in enumerate(edges):
        if (emask>>e)&1: rows[a]|=1<<b; rows[b]|=1<<a
    for v in range(n):
        if (d>>v)&1: rows[v]|=1<<v
    return rows

def find_family(n,N,rng,tries=400000):
    edges=[(a,b) for a in range(n) for b in range(a+1,n)]
    E=len(edges)
    for _ in range(tries):
        fam=[sym_from_mask(n,edges,rng.getrandbits(E),rng.getrandbits(n)) for _ in range(N)]
        if is_family(fam,n): return fam
    return None

rng=random.Random(7)
for n,N in ((2,2),(3,4),(4,4)):
    fam=find_family(n,N,rng)
    if not fam:
        print(f"n={n}: no {N}-family found by sampling"); continue
    ok=0; bad=0
    diag_before=[sum(((m[v]>>v)&1)<<v for v in range(n)) for m in fam]
    for _ in range(400):
        h=rand_gl(n,rng); hT=transpose(h,n)
        newfam=[matmul(matmul(h,M,n),hT,n) for M in fam]
        # check symmetry preserved
        for M in newfam:
            assert M==transpose(M,n)
        if is_family(newfam,n): ok+=1
        else: bad+=1
    # also confirm diag(hMh^T) = h diag(M)
    h=rand_gl(n,rng); hT=transpose(h,n)
    dcheck=True
    for M in fam:
        d=sum(((M[v]>>v)&1)<<v for v in range(n))
        M2=matmul(matmul(h,M,n),hT,n)
        d2=sum(((M2[v]>>v)&1)<<v for v in range(n))
        hd=0
        for v in range(n):
            if bin(h[v]&d).count('1')&1: hd|=1<<v
        if d2!=hd: dcheck=False
    print(f"n={n} N={N}: diagonals {diag_before} | congruence preserves family: "
          f"{ok} yes / {bad} no | diag(hMh^T)==h.diag(M): {dcheck}")
