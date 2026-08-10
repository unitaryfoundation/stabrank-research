"""Verify the exterior-algebra reformulation of the r(n) system and the
normalizations it implies.

E(M) = sum_T det(M_T) y_T.  Claim: E(M) = Omega_A ^ Delta_d, where A is the
alternating part, d the diagonal, Omega_A = sum_k A^{[k]} (divided-power
exponential) and Delta_d = prod_{v in supp d} (1 + y_v).

Family condition: sum_i E(M_i) = y_{[n]}.  Since Omega_A is a unit with
constant term 1 and y_{[n]} is the top form, Omega_A ^ y_{[n]} = y_{[n]},
so a COMMON alternating shift M_i -> M_i + A preserves families.
"""
import random, itertools

def det_f2(rows, idx):
    k=len(idx); r=[]
    for i in idx:
        x=0
        for j,vj in enumerate(idx): x|=((rows[i]>>vj)&1)<<j
        r.append(x)
    for c in range(k):
        piv=-1
        for i in range(c,k):
            if (r[i]>>c)&1: piv=i;break
        if piv<0: return 0
        r[c],r[piv]=r[piv],r[c]
        for i in range(k):
            if i!=c and ((r[i]>>c)&1): r[i]^=r[c]
    return 1

def subsets(n):
    return [[v for v in range(n) if (T>>v)&1] for T in range(1<<n)]

def Emap(M,n,subs):
    return [det_f2(M,s) for s in subs]

def pf(A,n,idx):           # Pfaffian = det over F2 for alternating
    return det_f2(A,idx) if len(idx)%2==0 else 0

def OmegaDelta(A,d,n,subs):
    """coefficient of y_T in Omega_A ^ Delta_d"""
    out=[]
    for T in range(1<<n):
        acc=0
        S=T
        # sum over subsets S of T with T\S contained in supp(d)
        sub=S
        while True:
            if (T & ~sub & ~d)==0:          # T\sub subset of supp(d)
                idx=[v for v in range(n) if (sub>>v)&1]
                if len(idx)%2==0: acc^=det_f2(A,idx)
            if sub==0: break
            sub=(sub-1)&T
        out.append(acc)
    return out

def is_family(fam,n):
    for x in range(1<<n):
        t=0
        for rows in fam:
            t^=det_f2([rows[v]^(((x>>v)&1)<<v) for v in range(n)],list(range(n)))
        if t!=1: return False
    return True

def split(M,n):
    d=sum(((M[v]>>v)&1)<<v for v in range(n))
    A=[M[v]&~(1<<v) for v in range(n)]
    return A,d

rng=random.Random(11)
# ---- check 1: E(M) = Omega_A ^ Delta_d
for n in (3,4,5):
    subs=subsets(n); bad=0
    for _ in range(300):
        M=[0]*n
        for a in range(n):
            for b in range(a+1,n):
                if rng.getrandbits(1): M[a]|=1<<b; M[b]|=1<<a
        for v in range(n):
            if rng.getrandbits(1): M[v]|=1<<v
        A,d=split(M,n)
        if Emap(M,n,subs)!=OmegaDelta(A,d,n,subs): bad+=1
    print(f"check1 n={n}: E(M) == Omega_A ^ Delta_d mismatches = {bad}/300")

# ---- check 2+3: common alternating shift, and the M_1 = 0 normalization
def find_family(n,N,rng,tries=300000):
    for _ in range(tries):
        fam=[]
        for _ in range(N):
            M=[0]*n
            for a in range(n):
                for b in range(a+1,n):
                    if rng.getrandbits(1): M[a]|=1<<b; M[b]|=1<<a
            for v in range(n):
                if rng.getrandbits(1): M[v]|=1<<v
            fam.append(M)
        if is_family(fam,n): return fam
    return None

for n,N in ((3,4),(4,4),(5,6)):
    fam=find_family(n,N,rng)
    if not fam: print(f"n={n} N={N}: none sampled"); continue
    okA=0
    for _ in range(200):
        A=[0]*n
        for a in range(n):
            for b in range(a+1,n):
                if rng.getrandbits(1): A[a]|=1<<b; A[b]|=1<<a
        if is_family([[fam[i][v]^A[v] for v in range(n)] for i in range(N)],n): okA+=1
    # normalize: kill M_1's alternating part, then its diagonal
    A1,d1=split(fam[0],n)
    g=[[fam[i][v]^A1[v] for v in range(n)] for i in range(N)]
    g=[[g[i][v]^(((d1>>v)&1)<<v) for v in range(n)] for i in range(N)]
    norm_ok = is_family(g,n) and all(r==0 for r in g[0])
    diags=[sum(((m[v]>>v)&1)<<v for v in range(n)) for m in g]
    print(f"n={n} N={N}: common-alt-shift preserves family {okA}/200 | "
          f"M_1->0 normalization valid: {norm_ok} | normalized diagonals {diags} "
          f"(xor={0 if len(diags)==0 else __import__('functools').reduce(lambda a,b:a^b,diags)})")
