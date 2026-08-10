"""How many diagonal patterns must an N-family exclusion actually consider?

Normalised families have sum_i d_i = 0 and are defined up to a common
translation, GL_n, and permutation of the N matrices.  The map
phi: F_2^N -> F_2^n, e_i -> d_i, has kernel containing the all-ones vector 1.
Translation changes phi only outside the even-weight subspace E, so the
GL_n-and-translation invariant is K = ker(phi) ^ E, a subspace of E (dim N-1)
containing 1.  Classification = such K modulo S_N.  Note this is INDEPENDENT
of n, provided n >= (N-1) - 1 so every image dimension is realisable.
"""
import itertools
from itertools import permutations

def orbits(N):
    E=[z for z in range(1<<N) if bin(z).count('1')%2==0]
    Eset=set(E); ones=(1<<N)-1
    # enumerate subspaces of E containing `ones`
    subs=set()
    def close(gens):
        S={0}
        for g in gens:
            S |= {s^g for s in S}
        return frozenset(S)
    # build all subspaces by closing over subsets of a basis of E... brute force
    # E has dim N-1; enumerate all subspaces via spanning sets of size <= N-1
    seen=set()
    stack=[frozenset({0, ones})]
    seen.add(stack[0])
    while stack:
        S=stack.pop()
        for g in E:
            if g in S: continue
            T=frozenset({s^g for s in S} | S)
            if T not in seen:
                seen.add(T); stack.append(T)
    subs=seen
    # S_N action
    def act(p,S):
        out=set()
        for z in S:
            w=0
            for i in range(N):
                if (z>>i)&1: w|=1<<p[i]
            out.add(w)
        return frozenset(out)
    perms=list(permutations(range(N)))
    reps=[]; done=set()
    for S in subs:
        if S in done: continue
        orb={act(p,S) for p in perms}
        done|=orb
        reps.append((S,len(orb)))
    return len(subs), reps

for N in (2,4,6):
    tot,reps=orbits(N)
    dims=sorted(( (N-1)-(len(S).bit_length()-1) , len(S).bit_length()-1) for S,_ in reps)
    print(f"N={N}: {tot} admissible subspaces, {len(reps)} orbits under S_{N}")
    for S,osz in sorted(reps,key=lambda r:-len(r[0])):
        k=len(S).bit_length()-1
        print(f"    dim K={k}  ->  diagonal span dim {(N-1)-k}   (orbit size {osz})")
