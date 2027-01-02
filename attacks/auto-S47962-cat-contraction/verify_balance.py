"""Check the two changes of control coefficients in Section 31.

The input is a set of integer identities and nonnegative multipliers.
Use verify_prefix.py for the earlier bound with the original controls.
"""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import json

import verify_prefix as p
from verify_prefix import G, SCALE, check, v, w, m, old

R = Q("1.3145375")
GOAL = 2606270000
PRICE = Q(70493278606738880766013419349101045818629,1105925656900000000)
Z = (0,0)
n = v.n


def inputs():
    matrices,lists,changes,groups = json.loads(
        Path(__file__).with_name("balance.json").read_text())
    check(v.ints([matrices,lists,changes,groups]),"integer certificate")
    U = {j:(tuple(a[:4]),tuple(a[4:])) for j,*a in matrices}
    dictionaries = [v.table(l) for l in lists]

    def get(index,scale):
        if index==-1:
            check(scale==0,"empty list")
            return {}
        check(0<=index<len(dictionaries) and scale!=0,"scaled list")
        return {k:(a*scale,b*scale) for k,(a,b) in dictionaries[index].items()}

    moves = {j:(get(a,b),get(c,d)) for j,a,b,c,d in changes}
    check(len(U)==len(matrices)==142 and len(moves)==len(changes)==304,
          "one matrix pair and one list pair at most per product")
    check(len(lists)==379 and len(U.keys()|moves.keys())==327,"distinct rows")
    print(len(U),"matrix pairs,",len(moves),"table pairs,",len(lists),"lists")
    return U,moves,groups


def factor(M):
    a,b,c,d = M
    check(a*d==b*c,"rank at most one")
    # For a nonzero matrix the outer product of a nonzero column and a
    # nonzero row is proportional to M. The scale does not affect price.
    return (a,c) if a or c else (b,d), (a,b) if a or b else (c,d)


def apply(M,z):
    a,b,c,d = M
    x,y = z
    return a*x+b*y,c*x+d*y


def transpose(M):
    a,b,c,d = M
    return a,c,b,d


def shifted(u,y,a):
    return u[0]-y[0]+a[0],u[1]-y[1]+a[1]


def reprice_row(j,f,g,left,right,children,cut,matrices,moves,dist):
    U,V = matrices.get(j,((0,)*4,(0,)*4))
    A,B = moves.get(j,({},{}))
    M = tuple(a*b for a in f for b in g)
    T = tuple(x+y+z for x,y,z in zip(M,U,V))
    h,k = factor(T)
    joint = w.norm(f,cut)*w.norm(g,cut)-w.norm(h,cut)*w.norm(k,cut)
    single = zeros = 0
    example = Counter()
    for z in n:
        # A referenced child stays together with its original control and
        # literals. All changes here are made outside that child.
        l = Z if (j,)+z in children else left[z][0]
        r = right[z]
        u = shifted(l,apply(transpose(U),z),A.get(z,Z))
        t = shifted(r,apply(V,z),B.get(z,Z))
        for before,after in ((l,u),(r,t)):
            single += n[z]*(w.norm(before,cut)-w.norm(after,cut))
            if j==7 and v.base.kind(before)!=v.base.kind(after):
                example[v.base.kind(before),v.base.kind(after)] += n[z]

    # The matrix changes cancel exactly in the literal table. Only the
    # two lists change zeros. The stored shifts are in units of 1/8192.
    for z in n:
        ref = (j,)+z
        if z not in A and not B:
            continue
        keep = ref in children
        check(not (keep and ref in dist),"no prefix inside a reserved child")
        for t in (n if z in A else B):
            change = v.dot(A.get(z,Z),t)+v.dot(B.get(t,Z),z)
            if not change:
                continue
            raw = 0 if keep else left[z][1][t]
            if ref in dist:
                c = dist[ref][t]
                delta = c[SCALE*(raw-change)]-c[SCALE*raw]
            else:
                delta = n[t]*(int(raw==change)-int(raw==0))
            zeros += n[z]*delta

    if j==7:
        check(M==(0,-7680,0,-7680) and T==(-3840,0,-3840,0),"example matrices")
        check(example=={(0,1):116285762560,(1,0):112451703040,(2,1):95123922560}
              and joint==zeros==0 and not A and not B,"example directions")
        print("Row 7",dict(example),"saving",Q(single,G))
    saving = (joint+G*single)//(G*G)+zeros
    check(saving>0,"strict saving in each selected row")
    return G*G*saving


def verify():
    v.q = v.flag_test(feedback=True)
    check(G*v.q==131506699,"control price")
    roots,base = v.starting_point()
    cut,change = old.op.costs(roots,R)
    rows = json.loads(Path(__file__).with_name("pairs730.json").read_text())[0]
    check(v.ints(rows) and len(rows)==730,"product rows")
    recipes,tables,jobs,_ = p.inputs()
    matrices,moves,groups = inputs()
    selected = matrices.keys()|moves.keys()
    reserved = {tuple(k) for row in rows for k in row[:2]}
    prices,dist = {},{}
    done = set()

    def observe(k,residual):
        if k in jobs:
            track = k[0] in moves and k not in reserved
            shifts = {t:Counter({0:n[t]}) for t in n} if track else None
            prices[k] = p.recipe(recipes[jobs[k]],tables,residual,R,shifts)
            if track:
                check(all(min(c.values())>=0 and sum(c.values())==n[t]
                          for t,c in shifts.items()),"complete shift histogram")
                dist[k] = shifts

    def reprice(j,*args):
        if j not in selected:
            return 0
        done.add(j)
        value = reprice_row(j,*args,matrices,moves,dist)
        dist.clear()
        return value

    for z,(_,residual) in roots.items():
        observe((0,)+z,residual)
    data = w.products(rows,roots,cut,observe,reprice)
    check(done==selected and prices.keys()==jobs.keys(),"all corrections applied")
    table,values,lower = p.strengthen(data,prices)
    w.verify_tests(table,values,lower,groups,GOAL)
    direct = {k[1:]:price for k,price in prices.items() if k[0]==0 and k not in values}
    extra = sum(m[z]*a for z,a in direct.items())
    check(len(direct)==30 and extra==6406766382033655,"separate prefix saving")
    used = set(direct)
    for x,y,masks in json.loads(Path(__file__).with_name("directions.json").read_text()):
        z = x,y
        check(z in roots and z not in used and (0,)+z not in values,"separate root")
        extra += old.saving(z,masks,roots[z][1],R)
        used.add(z)
    total = base+change-Q(GOAL*3**48,10**12)-extra
    check(total==PRICE,"final exact price")
    rate = Q("0.394555465554")
    two = v.base.ln(Q(2))
    bound = v.base.ln(total/2**75)
    check(v.base.ln(R)[1]<rate*two[0],"lower branch")
    check((192*Q("0.394555465553")-75)*two[1]<bound[0]
          and bound[1]<(192*rate-75)*two[0],"logarithm")
    print("Budget",total)
    print("Exact T exponent below 0.394555465554")
    print("PASS")


if __name__=="__main__":
    verify()
