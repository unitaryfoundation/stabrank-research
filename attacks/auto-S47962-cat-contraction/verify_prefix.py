"""Verify the prefix corrections in Section 30 with integer arithmetic."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, gcd, isqrt
from pathlib import Path
import json

import verify_directions as old
from verify_directions import v, w, m, G, check

R = Q("1.3145381")
GOAL = 2552390000
SCALE = 8192


def histogram(n, masks):
    # Pack the counts into digits. A term with h non-A letters and j
    # satisfied masks occupies digit h+(n+1)*j. No digit reaches 2^(n+1).
    step = n+1
    one = 1 << step
    done = [0]*n
    touch = [0]*n
    for j,e in enumerate(masks):
        if e==0:
            check(len(masks)==1, "empty mask alone")
            return [[comb(n,h)] for h in range(n+1)]
        done[e.bit_length()-1] |= 1<<j
        for k in range(n):
            if e>>k & 1:
                touch[k] |= 1<<j

    @lru_cache(maxsize=4096)
    def visit(i,live):
        if live==0:
            return (one+1)**(n-i)
        new = (live & done[i]).bit_count()
        hit = visit(i+1,live & ~done[i]) << (step*step*new)
        miss = visit(i+1,live & ~touch[i]) << step
        return hit+miss

    digits = visit(0,(1<<len(masks))-1)
    visit.cache_clear()
    table = [[(digits >> ((h+step*j)*step)) & (one-1)
              for j in range(1,len(masks)+1)] for h in range(step)]
    return table


def direction(h, r):
    x, y = [(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)][(h-2*r)%8]
    unit = SCALE >> ((h+1)//2)
    return x*unit, y*unit


def template(n, masks):
    if n==-1:
        check(masks==[0], "empty template")
        return None
    check(1<=n<=25 and 0<len(masks)==len(set(masks)), "template dimensions")
    k = masks[0].bit_count()
    for e in masks:
        check(0<e<2**n-1 and e.bit_count()==k, "uniform mask size")
        free = [j for j in range(n) if not e>>j & 1]
        check(all((b-a)%2 for a,b in zip(free,free[1:])), "alternating signs")
    table = histogram(n,masks)
    for h,row in enumerate(table):
        check(sum(row)<=comb(n,h), "subset count")
        check(sum(j*t for j,t in enumerate(row,1))==len(masks)*comb(n-k,h),
              "first moment")
    return n,k,len(masks),table


@lru_cache(None)
def cost(ell, kind, cutoff=R):
    P = v.base.branch_cost
    check(ell>0 and kind in (1,2), "nonempty correction")
    if kind==1:
        return Q(P(ell))
    return v.q*(P(ell)-(1-1/cutoff)*P(ell-1))


@lru_cache(None)
def counts(g, r, h):
    z = Counter()
    for j in range(h+1):
        z[direction(g+h,r+j)] += comb(h,j)
    return tuple(z.items())


def unit_saving(g,r,dx,dy,residual,template,n,cutoff=R,record=None):
    if template is None:
        k, copies, table = 0,1,histogram(n,[0])
    else:
        size,k,copies,table = template
        check(n==size, "suffix length")
    net = 0
    for h,row in enumerate(table):
        missed = sum(row)
        if not missed:
            continue
        for z,b in counts(g,r,h):
            a = v.dot(z,(dx,dy))
            if not a:
                continue
            if record is not None:
                for j,number in enumerate(row,1):
                    if number:
                        record(z,j*a,b*number)
            q,t = divmod(residual[z]*SCALE,a)
            if q==0 and t==0:
                net -= b*missed
            elif t==0 and 1<=q<=copies:
                net += b*row[q-1]
    gain = net-copies*cost(n-k,v.base.kind((dx,dy)),cutoff)
    check(gain>0, "profitable correction")
    return gain


def recipe(rules, tables, raw, cutoff=R, shifts=None):
    # Use the first nonzero entry in v.n order to fix the overall sign.
    d = gcd(*(raw[z] for z in v.n))
    check(d>0, "nonzero residual")
    if next(raw[z] for z in v.n if raw[z])<0:
        d = -d
    residual = {z:raw[z]//d for z in v.n}
    ruleset = {(p,g,r):(j,x,y) for p,g,r,j,x,y in rules}
    check(len(rules)==len(ruleset)>0, "one rule per prefix class")
    live = Counter({(0,0,0):1})
    gain = Q(0)
    for p in range(max(key[0] for key in ruleset)+1):
        check(p<25, "prefix length")
        children = Counter()
        for key,a in live.items():
            _,g,r = key
            if key in ruleset:
                j,x,y = ruleset.pop(key)
                check(0<=j<len(tables), "template ID")
                def record(z,shift,count):
                    # The caller uses units of 1/SCALE in the original table.
                    shifts[z][d*shift] += a*count
                    shifts[z][0] -= a*count

                gain += a*unit_saving(g,r,x,y,residual,tables[j],25-p,cutoff,
                                      record if shifts is not None else None)
                continue
            for t,u in [(0,0),(1,0),(1,1)]:
                children[p+1,g+t,(r+u)%4] += a
        live = children
    check(not ruleset, "all prefixes reached")
    return int(gain)


def inputs():
    with Path(__file__).with_name("prefix.json").open() as f:
        masks, recipes, ids, groups = json.load(f)
    check(v.ints([masks,recipes,ids,groups]), "integers")
    tables = [template(*t) for t in masks]
    jobs = {(j,a,b):i for j,a,b,i in ids}
    check(len(jobs)==len(ids) and set(jobs.values())==set(range(len(recipes))),
          "one recipe per selected state")
    print(len(tables),"templates",len(recipes),"recipes",len(ids),"states")
    return recipes, tables, jobs, groups


def example(residual, rules, raw_masks):
    check(len(rules)==4 and
          all(p==g==4 and raw_masks[j] is None and (x,y)==(0,122880)
              for p,g,r,j,x,y in rules), "example rules")
    counts = []
    for z in v.n:
        a = Q(residual[z],-7247757312)
        diff = int(a==15*z[1])-int(a==0)
        if diff:
            h = 27-v.dot(z,z).bit_length()
            size = comb(21,h-4)*v.n[z]//comb(25,h)
            counts.append((z,h,diff*size))
    check(len(counts)==7 and sum(c for z,h,c in counts if c>0)==24458380800
          and sum(c for z,h,c in counts if c<0)==-10594648064, "example counts")
    check(sum(c for z,h,c in counts)-16*v.base.branch_cost(21)==2641193008,
          "example saving")
    print("Row 433",counts)


def strengthen(data, prices):
    table,values,lower = data
    lower = lower.copy()
    add = Counter()
    for ref,gain in prices.items():
        if ref in values:
            check(G*gain<=values[ref], "state price")
            lower[ref] = max(lower[ref],G*gain)
        elif ref[0]>0:
            add[ref[0]] += G**2*gain*v.n[ref[1:]]
    out = []
    for j,(l,k,a,b,s,kids) in enumerate(table,1):
        s += add[j]
        check(s<=a*b, "joint price")
        if l==k:
            rad = (a+b)**2-4*s
            lower[l] = max(lower[l],(a+b-isqrt(rad)-1)//2)
        out.append((l,k,a,b,s,kids))
    print(len(add),"rows with a direct deduction",
          sum(t in values for t in prices),"initial price cuts")
    return out,values,lower


def verify():
    v.q = v.flag_test(feedback=True)
    check(G*v.q==131506699, "control price")
    roots,base = v.starting_point()
    cut,change = old.op.costs(roots,R)
    rows = json.loads(Path(__file__).with_name("pairs730.json").read_text())[0]
    check(v.ints(rows) and len(rows)==730, "product rows")
    recipes,tables,jobs,groups = inputs()
    prices = {}

    def observe(ref, residual):
        if ref in jobs:
            check(ref not in prices,"distinct state")
            prices[ref] = recipe(recipes[jobs[ref]],tables,residual)
            if ref==(433,64,0):
                example(residual,recipes[jobs[ref]],tables)
                check(prices[ref]==2641193008, "example recipe")

    for z,(_,residual) in roots.items():
        observe((0,)+z,residual)
    data = w.products(rows,roots,cut,observe)
    check((433,64,0) in jobs and (433,64,0) not in data[1], "direct example")
    check(prices.keys()==jobs.keys(), "all states reached")
    table,values,lower = strengthen(data,prices)
    w.verify_tests(table,values,lower,groups,GOAL)
    direct = {k[1:]:gain for k,gain in prices.items() if k[0]==0 and k not in values}
    extra = sum(m[z]*a for z,a in direct.items())
    print(len(direct),"direct roots save",extra)
    old_masks = json.loads(Path(__file__).with_name("directions.json").read_text())
    used = set(direct)
    for x,y,masks in old_masks:
        z = x,y
        check(z in roots and z not in used and (0,)+z not in values,
              "distinct, unpaired root")
        used.add(z)
        extra += old.saving(z,masks,roots[z][1],R)
    B = base+change-Q(GOAL*3**48,10**12)-extra
    print("Budget",B)
    check(B==Q(44061309820526501536722094863758042750947449,
               691204166540644000000), "final price")
    rate = Q("0.394555972143")
    log2 = v.base.ln(Q(2))
    check(v.base.ln(R)[1]<rate*log2[0], "lower branch")
    log = v.base.ln(B/2**75)
    check((192*Q("0.394555972142")-75)*log2[1]<log[0]
          and log[1]<(192*rate-75)*log2[0], "logarithm")
    print("Exact T exponent below 0.394555972143")
    print("PASS")


if __name__=="__main__":
    verify()
