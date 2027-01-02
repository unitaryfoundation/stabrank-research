"""Verify the strengthened price inequality using exact integer arithmetic.

All products and all tests are reconstructed from compact lists of directions
and nonnegative integer multipliers. The linear optimizer is not needed.
"""
from collections import Counter
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import json

import verify_nested as v

check, m, n = v.check, v.m, v.n
G = 10**8
L = 10**16
TARGET = 2382970000  # units of 3^48/10^12


def norm(f, discount=0):
    # In Section 26 a direction of kind 2 can use a cheaper control.
    return int(G*v.norm(f))-(discount if v.base.kind(f)==2 else 0)


def single(f, r, discount=0):
    return norm(f, discount)+G*sum(n[w] for w in n if r[w])


def products(rows, roots, discounts=None, observe=None, reprice=None):
    cut = Counter() if discounts is None else dict(discounts)
    states = {(0,)+z: item for z, item in roots.items()}
    refs = {tuple(t) for row in rows for t in row[:2]}
    check(all((0,)+z not in refs for z,_,_ in v.PATCHES), "masks separate")
    lower = Counter()
    table = []
    for j,(ll,kk,dx,dy) in enumerate(rows,1):
        l,k = tuple(ll),tuple(kk)
        check(l in states and k in states, "references")
        f,p = states[l]
        g,q = states[k]
        d,e = v.table(dx),v.table(dy)
        r,s = v.trim(p,d,e),v.trim(q,e,d)
        a,b = single(f,r,cut[l]),single(g,s,cut[k])
        left = {}
        right = {t:v.times(s[t],f,e.get(t,v.ZERO)) for t in n}
        joint = norm(f,cut[l])*norm(g,cut[k])+G*sum(
            n[t]*norm(right[t],cut[l]) for t in n)
        children = {}
        for w in n:
            change = d.get(w,v.ZERO)
            h = v.times(r[w],g,change)
            y = {t:r[w]*s[t]-v.dot(change,t)-v.dot(e.get(t,v.ZERO),w)
                 for t in n}
            joint += G*n[w]*single(h,y,cut[k])
            if reprice is not None:
                left[w] = h,y
            child = (j,)+w
            if observe is not None:
                observe(child,y)
            if child in refs:
                check(l[0]==k[0]==0, "children of roots only")
                states[child] = h,y
                cut[child] = cut[k]  # the child is on the second path
                children[child] = G*n[w]
        if reprice is not None:
            check(cut[l]==cut[k], "common control discount")
            joint -= reprice(j,f,g,left,right,children,cut[l])
            check(joint>=0, "nonnegative joint price")
        if l==k:
            rad = (a-b)**2+4*joint
            # Strict upward rounding of the square root is conservative.
            lower[l] = max(lower[l],(a+b-isqrt(rad)-1)//2)
        table.append((l,k,a,b,a*b-joint,children))
    print(len(rows),"products",len(refs),"states",len({k[0] for k in refs})-1,
          "parents",sum(x>0 for x in lower.values()),"positive initial bounds")
    return table,{k:single(*states[k],cut[k]) for k in refs},lower


def verify_tests(table,values,lower,groups,goal=TARGET):
    budget = {k:9*L*G*m[k[1:]] if k[0]==0 else 0 for k in values}
    target = 9*L*G**2*3**48*goal//10**12
    pool = [[0]*len(table)]
    for step,group in enumerate(groups):
        # All tests of a stage use the bounds from the preceding stage.
        terms = []
        for i,j,a,b,s,children in table:
            u,w = min(a,lower[i]),min(b,lower[j])
            terms.append((i,j,b-w,a-u,s-u*w,children))
        result = lower.copy()
        for ref,delta,prev,patches in group:
            check(0<=prev<len(pool), "earlier vector")
            vec = pool[prev].copy()
            for index,z in patches:
                check(0<=index<len(vec) and z>=0, "coefficient")
                vec[index] = z
            pool.append(vec)
            C = Counter()
            rhs = 0
            for h,(i,j,a,b,s,children) in zip(vec,terms):
                C[i] += h*a
                C[j] += h*b
                rhs += h*s
                for child,c in children.items():
                    C[child] -= h*c
            k = tuple(ref)
            bump = delta*G*3**25
            if k:
                check(k in values and bump>0, "auxiliary test")
                C[k] -= bump
            else:
                check(delta==0 and step+1==len(groups) and len(group)==1, "last test")
            # Use the opposite endpoint for a negative coefficient.
            loss = sum((C[j]-budget[j])*(val if C[j]>=budget[j] else lower[j])
                       for j,val in values.items())
            if k:
                result[k] = max(result[k],(rhs-loss-target)//bump)
            else:
                check(rhs-loss>=target, "certified contradiction")
                print("Final test in units of 3^48/10^12",
                      float(Q((rhs-loss)*10**12,9*L*G**2*3**48)))
                print("Certified saving",goal)
                return
        print("Stage",step+1,len(group),"tests",sum(result[k]>lower[k] for k in values),"increases")
        lower = result
    raise ArithmeticError("no final test")


def verify():
    v.q = v.flag_test()
    check(v.q*G==131506809, "control price")
    roots,base = v.starting_point()
    data = json.loads(Path(__file__).with_name("quadratic.json").read_text())
    check(v.ints(data), "integer certificate")
    rows,groups = data
    verify_tests(*products(rows,roots),groups)
    base -= v.extra_masks([],roots)
    base -= Q(TARGET*3**48,10**12)
    print("Combined price",base)
    check(base==Q(1278664614443428216950380764091,20000000), "combined price")
    v.capped(base,"0.3945663948350","0.3945663948352")
    print("PASS")


if __name__=="__main__":
    verify()
