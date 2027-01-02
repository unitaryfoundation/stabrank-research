"""Independent arithmetic examples and scalar bounds for FIBERS.md."""
from itertools import combinations, permutations
from math import gcd
from random import Random


def check(p,why):
    if not p:
        raise ValueError(why)


def rank(M):
    """Exact integral elimination, including rectangular matrices."""
    pivots={}
    for v in M:
        v=list(v)
        for j in range(len(v)):
            if v[j]==0:
                continue
            if j not in pivots:
                pivots[j]=v
                break
            h=pivots[j]
            d=gcd(v[j],h[j])
            w,z=h[j]//d,v[j]//d
            v=[w*x-z*y for x,y in zip(v,h)]
    return len(pivots)


def compress(z,s):
    ans=0
    while s:
        ans=2*ans+bool(z&s&-s)
        s&=s-1
    return ans


def mixed(n,b,entries):
    d=1<<n
    c=d//b
    ans=[]
    for s in range(d):
        p=1<<s.bit_count()
        M=[[0]*(d//p*c) for _ in range(p*b)]
        for z,i,j,w in entries:
            M[p*i+compress(z,s)][d//p*j+compress(z,d-1-s)]=w
        ans.append(rank(M))
    return ans


def perm_ranks(n,b,g):
    return mixed(n,b,[(i,y%b,y//b,1) for i,y in enumerate(g)])


def scalar_checks():
    for z in range(2,17):
        for q in range(1,17):
            for a in range(1,min(z,q)+1):
                if 3*a<z+q:
                    continue
                if q>=2*z-2:
                    check(a==z,"injective evaluation")
    # The two sides of a complementary pair in the 2 by 8 case.
    pairs=[]
    for u in range(2,9):
        for v in range(2,9):
            if max(u,v)<8 and (u<6 or v<6):
                continue
            low=min(u,v)<=3
            check(u+v>=12-2*low,"pair bound")
            pairs.append((u,v))
    edges=list(combinations(range(4),2))
    for k in range(4):
        for bad in combinations(edges,k):
            if any(tuple(i for i in range(4) if i not in e) in bad for e in bad):
                continue
            incident=set().union(*bad)
            cost=2+8+4*4+4*5+3*len(incident)+36-2*k
            check(cost>=82,"unbalanced count")
    # Each deficient singleton costs 1 relative to the baseline 12.
    for p in range(3,9):
        for q in range(3,9):
            if max(p,q)<8 and (p<6 or q<6):
                continue
            check(p+q>=12-int(min(p,q)==3),"balanced singleton bound")
    check(2*4+4*12-2+3*9==81,"balanced sum")
    for r in range(3,17):
        for t in range(3,17):
            if (r<4 and t<6) or (t<4 and r<6) or (r,t)==(4,4):
                continue
            check(r+t>=9,"balanced pair bound")
    print("Rank-count inequalities passed")


def exercise(n,b,rs):
    d=1<<n
    c=d//b
    check(len(rs)==d and rs[0]==b and rs[-1]==c,"end cuts")
    check(sum(rs)>=3**n,"sum")
    for s,r in enumerate(rs):
        p=1<<s.bit_count()
        t=rs[d-1-s]
        if b==2 and r<2*p and t<2*d//p:
            check(2*r>=3*p and 2*t>=3*d//p,"disjoint relations")
        if n==4 and b==4:
            if p==2 and r<8 and t<8:
                check(r>=6 and t>=6,"dual pencil")
            if p==4 and r<4:
                check(t>=6,"small balanced rank")
            if p==4 and r<=2:
                check(t==16,"transpose")
        if b==2 and p==2 and r<=3:
            check(t==d,"two by two transpose")
        if r==d:
            for u,z in enumerate(rs):
                check(z<<((u^s).bit_count())>=d,"full cut")


def run():
    scalar_checks()
    nofull=[0,0,0]
    num=0
    for n in (1,2,3):
        for g in permutations(range(1<<n)):
            rs=perm_ranks(n,2,g)
            exercise(n,2,rs)
            num+=1
            nofull[n-1]+=max(rs)<1<<n
    print("Permutations through three inputs",num,"without full cut",nofull)
    rand=Random(47939)
    for b in (2,4):
        keep=None
        count=0
        for _ in range(4096):
            p=rand.sample(range(16),16)
            r=perm_ranks(4,b,p)
            exercise(4,b,r)
            if 16 not in r:
                count+=1
                keep=min(keep or (sum(r),p,r),(sum(r),p,r))
        print("Permutations at b =",b,"without full cut",count,"least sampled",keep)
        for _ in range(96):
            M=[[int(i==j)for j in range(16)] for i in range(16)]
            for i in range(rand.randrange(4,130)):
                a,h=rand.sample(range(16),2)
                t=rand.choice([-2,-1,1,2])
                M[a]=[x+t*y for x,y in zip(M[a],M[h])]
            check(rank(M)==16,"invertible")
            T=[(j,i%b,i//b,w)for i,row in enumerate(M)for j,w in enumerate(row)if w]
            exercise(4,b,mixed(4,b,T))
    print("PASS")


if __name__=="__main__":
    run()
