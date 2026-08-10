"""Does the degree-3 mechanism reach N = 6?

Degree 3 of the family identity, read at 3-sets {v} u {a,b} with v in the
diagonal support S and a,b outside it, gives  sum_{i in I_v} (A_i)_{ab} = 0,
where I_v = {i : (d_i)_v = 1}.  Degree 2 read at {a,b} gives
sum_i (A_i)_{ab} = 0.  So the vector x = ((A_2)_{ab},...,(A_N)_{ab}) lies in
the kernel of the matrix whose rows are the rows of D = [d_2 ... d_N] together
with the all-ones vector.  Edges outside S are killed exactly when that matrix
has rank N-1.
"""
import itertools
from itertools import permutations

def rank_f2(rows, ncols):
    rows=[r for r in rows]; rank=0
    for c in range(ncols):
        piv=None
        for i in range(rank,len(rows)):
            if (rows[i]>>c)&1: piv=i;break
        if piv is None: continue
        rows[rank],rows[piv]=rows[piv],rows[rank]
        for i in range(len(rows)):
            if i!=rank and ((rows[i]>>c)&1): rows[i]^=rows[rank]
        rank+=1
    return rank

def orbit_reps(N):
    E=[z for z in range(1<<N) if bin(z).count('1')%2==0]
    ones=(1<<N)-1
    seen={frozenset({0,ones})}; stack=[frozenset({0,ones})]
    while stack:
        S=stack.pop()
        for g in E:
            if g in S: continue
            T=frozenset({s^g for s in S}|S)
            if T not in seen: seen.add(T); stack.append(T)
    def act(p,S):
        out=set()
        for z in S:
            w=0
            for i in range(N):
                if (z>>i)&1: w|=1<<p[i]
            out.add(w)
        return frozenset(out)
    perms=list(permutations(range(N))); reps=[]; done=set()
    for S in seen:
        if S in done: continue
        done |= {act(p,S) for p in perms}
        reps.append(S)
    return reps

for N in (4,6):
    print(f"=== N={N} ===")
    for K in sorted(orbit_reps(N), key=lambda S:-len(S)):
        dimK=len(K).bit_length()-1
        s=(N-1)-dimK                     # dim of the diagonal span
        # realise: d_i = image of e_i under a map with kernel-on-E equal to K.
        # take coordinates given by a basis of the annihilator of K in F_2^N.
        ann=[]
        for f in range(1<<N):
            if all(bin(f&z).count('1')%2==0 for z in K): ann.append(f)
        # basis of ann
        basis=[]; 
        for f in ann:
            if rank_f2(basis+[f], N) > len(basis): basis.append(f)
        # d_i has coordinate j equal to bit i of basis[j]; drop i=0 (d_1 = 0)
        # rows of D indexed by j, columns by i=1..N-1
        rows=[]
        for f in basis:
            r=0
            for i in range(1,N):
                if (f>>i)&1: r|=1<<(i-1)
            rows.append(r)
        # d_1 must be 0: every functional must vanish on e_0
        ok=all(not (f&1) for f in basis)
        allones=(1<<(N-1))-1
        rk=rank_f2(rows+[allones], N-1)
        print(f"  dim K={dimK}, diagonal span s={s}, |basis|={len(basis)}, "
              f"d_1=0 realisable: {ok}, rank(rows+1) = {rk} / {N-1}"
              f"  -> edges outside S killed: {rk==N-1}")
