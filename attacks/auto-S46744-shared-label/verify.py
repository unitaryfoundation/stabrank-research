"""Finite checks for the full Pauli orbit. Python 3.10+, standard library."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt


def check(ok, msg):
    if not ok:
        raise ArithmeticError(msg)


def partitions():
    # A repeated element gets a distinct position j.
    trials = 0
    for b in (1, 2):
        words = list(product(range(4), repeat=b))
        ssets = [list(ss) for k in range(1, min(len(words), 4)+1)
                 for ss in combinations(words, k)]
        ssets += [words, words*2, words[1:]+words[2::2]]
        for S in ssets:
            seen = set()
            for h in words:
                for j, s in enumerate(S):
                    u = tuple((h[i]+s[i]) % 4 for i in range(b))
                    seen.add((u, j))
                    for x in product(range(2), repeat=b):
                        check(sum(x[i]*(s[i]+h[i]-u[i]) for i in range(b)) % 4 == 0,
                              "column translation")
            check(len(seen) == len(S)*len(words), "block partition")
            trials += 1
    print("Shared-register partitions:", trials)


def lagrangians(n):
    d = 2**n

    def commute(u, v):
        return (((u//d) & v).bit_count()+((v//d) & u).bit_count()) % 2 == 0

    spaces = {frozenset([0])}
    for _ in range(n):
        spaces = {L.union(x ^ y for y in L)
                  for L in spaces for x in range(1,d*d)
                  if x not in L and all(commute(x,y) for y in L)}
    for x in range(1,d*d):
        check(sum(x in L for L in spaces)*(d+1) == len(spaces), "incidence")
    return spaces


def collisions():
    cases = 0
    for n in (1, 2, 3):
        d = 2**n
        Ls = lagrangians(n)
        labels = range(d*d)
        for m in range(1,d*d+1):
            sets = combinations(labels,m) if n<=2 and m<=4 else (range(m),)
            for S in sets:
                total = 0
                for L in Ls:
                    counts = {}
                    for x in S:
                        key = min(x ^ y for y in L)
                        counts[key] = counts.get(key,0)+1
                    total += sum(z*z for z in counts.values())
                check(total*(d+1) == len(Ls)*m*(m+d), "second moment")
                cases += 1
    print("Collision tests:", cases)


def constants():
    def logpart(x):  # ln on [1,2] by the atanh series
        check(1<=x<=2, "log range")
        v=(x-1)/(x+1)
        s=2*sum(v**j/j for j in range(1,50,2))
        return s,s+2*v**51/(51*(1-v*v))

    ll,lh = logpart(Q(2))

    def binary(x):
        e=0
        while x>2:
            x/=2
            e+=1
        while x<1:
            x*=2
            e-=1
        l,h=logpart(x)
        return e+l/lh,e+h/ll

    def certify(lo, hi, k, name):
        check(Q(k,10**9)<lo<=hi<Q(k+1,10**9), name)
        print(name, "in", (k,k+1), "x 10^-9")

    def rate(x):
        check(x>Q(1,4), "monotonicity")
        return x-Q(1,2)+1/(16*x)

    def root(h, upper):
        y=h*h-Q(1,4)
        scale=10**17
        z=isqrt(int(y*scale**2))
        check(z*z<=y*scale**2<(z+1)**2, "root bracket")
        return (h+Q(z+upper,scale))/2

    al,ah=binary(Q(4,3))
    check(ah < 1/(2*lh), "entropy constant")
    certify(rate(al),rate(ah),65626301,"Liu-Zhou")
    tl,th=1-1/(16*al*al),1-1/(16*ah*ah)
    ul,uh=Q(1,2)+1/(8*ah),Q(1,2)+1/(8*al)
    certify(ul+tl,uh+th,1438345806,"M3 price")
    certify(Q(107,100)+tl*(1-ah),Q(107,100)+th*(1-al),1442719504,"M3 threshold")
    certify(Q(107,100)+tl,Q(107,100)+th,1707168201,"M4 threshold")
    sl,sh=root(Q(3,2)-ah,0),root(Q(3,2)-al,1)
    certify(sl,sh,1023922739,"s ceiling")
    certify(rate(sl-1+al),rate(sh-1+ah),81342154,"rate ceiling")
    xl,xh=1-ah+root(Q(57,100),0),1-al+root(Q(57,100),1)
    for l,h,k in ((sl,sh,2033440446),(xl,xh,2009451591)):
        check(binary(Q(k,10**9))[1]<l<=h<binary(Q(k+1,10**9))[0], "wire dimension")
    certify(rate(al+Q(7,1000)),rate(ah+Q(7,1000)),70128605,"target")


def rank(a):
    a = [list(map(Q,row)) for row in a]
    r = 0
    for j in range(len(a[0])):
        for i in range(r,len(a)):
            if a[i][j]:
                a[r],a[i] = a[i],a[r]
                for k in range(r+1,len(a)):
                    c = a[k][j]/a[r][j]
                    a[k] = [u-c*v for u,v in zip(a[k],a[r])]
                r += 1
                break
    return r


def koszul():
    for p,q,want in ((1,4,3),(2,2,6),(4,1,3)):
        # In row-major order of a_ij, take I, X and Z as the duals.
        A = [(1,0,1),(0,1,0),(0,1,0),(1,0,-1)]
        F = [[(v==b)*A[q*i+j][u]-(u==b)*A[q*i+j][v]
              for i in range(p) for b in range(3)]
             for j in range(q) for u,v in combinations(range(3),2)]
        check(rank(F)==want, "Koszul rank")
    for b in range(1,5):
        grid=list(product(range(3), repeat=b))
        check(min(sum(all(i!=j for i,j in zip(v,x)) for x in grid)
                  for v in grid)==2**b, "product slices")
    edges=[(i,j,(i+j)%3) for i in range(2) for j in range(3)]
    wt=[int(k!=2)-int(j==0) for i,j,k in edges]
    check(min(wt)==0 and sum(wt)==2, "three-letter degeneration")
    for i in (0,1):
        check(sum(w==0 and a==i for (a,_,_),w in zip(edges,wt))==2, "pieces")
    print("Product slices and Koszul ranks: OK")


if __name__ == "__main__":
    partitions()
    collisions()
    constants()
    koszul()
