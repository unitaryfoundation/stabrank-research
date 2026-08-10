# /// script
# requires-python = ">=3.10"
# ///
"""Test the Pfaffian additivity lemma and its claimed generalization.

Claim: for symmetric zero-diagonal u,v over F2 of even size n, if
beta_T(u,v) = 0 for every 4-subset T, then Pf_n(u+v) = Pf_n(u) + Pf_n(v).
Over F2, Pf = det for zero-diagonal symmetric matrices.
"""
import random, itertools, sys

def det_f2(rows, idx):
    k=len(idx)
    r=[]
    for i in idx:
        x=0
        for j,vj in enumerate(idx):
            x |= ((rows[i]>>vj)&1)<<j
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

def mk(n, edges, mask):
    rows=[0]*n
    for e,(a,b) in enumerate(edges):
        if (mask>>e)&1:
            rows[a]|=1<<b; rows[b]|=1<<a
    return rows

def run(n, trials, cap):
    edges=[(a,b) for a in range(n) for b in range(a+1,n)]
    E=len(edges)
    T4=list(itertools.combinations(range(n),4))
    bad=0; tested=0; nontriv=0
    rng=random.Random(20260809+n)
    for _ in range(trials):
        um=rng.getrandbits(E)
        U=mk(n,edges,um)
        # beta_T(u, .) is linear in v: build matrix rows over F2
        M=[]
        for T in T4:
            row=0
            for e in range(E):
                V=mk(n,edges,1<<e)
                b=det_f2([U[i]^V[i] for i in range(n)],T)^det_f2(U,T)^det_f2(V,T)
                row|=b<<e
            M.append(row)
        # kernel by Gaussian elimination on the E-column system
        piv={}; basis=list(M)
        rows=[]
        for r in basis:
            for p,pr in piv.items():
                if (r>>p)&1: r^=pr
            if r:
                p=r.bit_length()-1; piv[p]=r; rows.append(r)
        free=[c for c in range(E) if c not in piv]
        ker=[]
        for fc in free:
            vec=1<<fc
            for p in sorted(piv):
                pr=piv[p]
                s=bin(pr & vec).count('1')&1
                if s: vec|=1<<p
            ker.append(vec)
        # enumerate kernel elements (cap the count)
        d=len(ker)
        total=1<<d
        sample=range(total) if total<=cap else [rng.randrange(total) for _ in range(cap)]
        for c in sample:
            vm=0
            for i in range(d):
                if (c>>i)&1: vm^=ker[i]
            V=mk(n,edges,vm)
            # confirm hypothesis really holds
            ok=all(det_f2([U[i]^V[i] for i in range(n)],T)^det_f2(U,T)^det_f2(V,T)==0 for T in T4)
            if not ok: print("HYP CONSTRUCTION BUG"); return
            tested+=1
            full=tuple(range(n))
            lhs=det_f2([U[i]^V[i] for i in range(n)],full)
            rhs=det_f2(U,full)^det_f2(V,full)
            if det_f2(U,full) or det_f2(V,full) or lhs: nontriv+=1
            if lhs!=rhs:
                bad+=1
                print(f"COUNTEREXAMPLE n={n} u={um:0{E}b} v={vm:0{E}b}")
    print(f"n={n}: {tested} (u,v) pairs satisfying the hypothesis, "
          f"{nontriv} with some Pf nonzero, violations = {bad}")

run(6, 300, 64)
run(8, 60, 40)
run(10, 12, 12)
