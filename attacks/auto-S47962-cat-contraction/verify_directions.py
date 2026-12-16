"""Check Section 29. All quantities in the inequalities are rational."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
from pathlib import Path
import json

import verify_open as op
from verify_open import G, v, w, m, check

R = Q("1.3145388")
GOAL = 2467350000


def saving(z, masks, residual, cutoff=R):
    # Each mask is a set of sites written in hex and a pair of integers
    # giving its direction in units of 1/32. Labels use units of 1/16.
    D = []
    total = Q(0)
    P = v.base.branch_cost
    for word,x,y in masks:
        e = int(word,16)
        check(0<e<2**25-1 and (x,y)!=(0,0), "mask and direction")
        keep = [i for i in range(25) if not (e>>i)&1]
        check(all((j-i)%2 for i,j in zip(keep,keep[1:])), "alternating signs")
        n = len(keep)
        cost = P(n)
        if v.base.kind((x,y))==2:
            cost = v.q*(P(n)-P(n-1)*(1-1/cutoff))
        total+=cost
        D.append((e,(x,y)))
    # Group the 25-letter words by the exact set of A positions.
    # For each possible size s, tabulate the gain at a combined direction.
    by_size = []
    for s in range(26):
        t = [(a,n//comb(25,s)) for a,n in v.n.items() if v.dot(a,a)==1<<(s+1)]
        check(sum(n for a,n in t)==2**(25-s), "label counts")
        by_size.append(t)

    @lru_cache(None)
    def hits(s,x,y):
        return sum(n for a,n in by_size[s] if residual[a]==v.dot(a,(x,y)))

    # Number of mask subfamilies by union size and multiset of directions.
    # At large union size, prune only when no possible sum can change a hit.
    dirs = sorted(set(d for _,d in D))
    check(len(dirs)<=2,"at most two directions per label")
    use=[(e,dirs.index(d))for e,d in D]
    tab=Counter()
    last=25
    # Exclude a large size only when no attainable direction can affect it.
    # The box includes all sums, even from incompatible masks.
    sizes=[sum(d==t for e,d in D)for t in dirs]

    def box(j,x,y):
        if j==len(dirs):
            yield x,y
            return
        a,b=dirs[j]
        for i in range(sizes[j]+1):
            yield from box(j+1,x+a*i,y+b*i)

    all_sums=set(box(0,0,0))
    while last>=0 and all(hits(last,x,y)==hits(last,0,0) for x,y in all_sums):
        last-=1
    check(last>=0,"some affected weight")

    def walk(start,e,counts):
        for j in range(start,len(use)):
            mask,k=use[j]
            union=e|mask
            l=union.bit_count()
            if l>last:
                continue
            u=list(counts)
            u[k]+=1
            c=tuple(u)
            tab[l,c]+=1
            walk(j+1,union,c)

    walk(0,0,(0,)*len(dirs))

    @lru_cache(None)
    def diff(s,c,x=0,y=0):
        for j,count in enumerate(c):
            if count:
                r=c[:j]+(count-1,)+c[j+1:]
                a,b=dirs[j]
                return diff(s,r,x+a,y+b)-diff(s,r,x,y)
        return hits(s,x,y)

    extra=sum(mult*sum(comb(25-l,s-l)*diff(s,c) for s in range(l,last+1))
              for (l,c),mult in tab.items())
    print(z,len(masks),"masks",last,"last size",extra,"extra zeros",
          sum(tab.values()),"contributing subfamilies",max(sum(c) for l,c in tab))
    print("Cost",total,"weighted savings",float(m[z]*(extra-total)/10**18))
    print("General branch counts",dict(Counter(25-m.bit_count() for m,d in D if v.base.kind(d)==2)))
    return m[z]*(extra-total)


def verify():
    v.q=v.flag_test(feedback=True)
    check(G*v.q==131506699,"control price")
    roots,base=v.starting_point()
    cut,change=op.costs(roots,R)
    rows,groups=json.loads(Path(__file__).with_name("pairs730.json").read_text())
    check(v.ints(rows) and v.ints(groups),"integer pair data")
    used={tuple(t) for row in rows for t in row[:2]}
    data=w.products(rows,roots,cut)
    w.verify_tests(*data,groups,GOAL)
    table=json.loads(Path(__file__).with_name("directions.json").read_text())
    used_z=set()
    savings=Q(0)
    for x,y,masks in table:
        z=x,y
        check(z in roots and z not in used_z and (0,)+z not in used,
              "distinct unused root")
        used_z.add(z)
        savings+=saving(z,masks,roots[z][1])
    A=base+change-Q(GOAL*3**48,10**12)
    B=A-savings
    print("Before masks",A)
    print("Combined price",B)
    check(B==Q(68853202534898409839527037651028157408449257,
               1080007660440900000000),"combined price")
    check(len(used_z)==4 and sum(len(t[2]) for t in table)==142,"lists")
    rate=Q("0.394556772404")
    log2=v.base.ln(Q(2))
    check(v.base.ln(R)[1]<rate*log2[0],"small price")
    log=v.base.ln(B/2**75)
    check((192*Q("0.394556772403")-75)*log2[1]<log[0]
          and log[1]<(192*rate-75)*log2[0],"logarithm")
    print("Exact T exponent below 0.394556772404")
    print("PASS")


if __name__=="__main__":
    verify()
