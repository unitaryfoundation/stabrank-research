"""Check the conditional cover in Section 17 by rational arithmetic."""
import json
from pathlib import Path
from math import comb
from fractions import Fraction as Q

import verify as old

require = old.require
file = Path(__file__).with_name("neighbors.json")
X = old.circle_pair(848,2941)
RHO = Q(16173112,10**8)

LOW = [
    (0,307,1058,0,24131), (11729,118,377,0,20600),
    (24067,21,61,1,20000), (34940,107,284,2,20000),
    (44870,142,353,2,20000), (53890,103,246,3,20000),
    (61326,131,305,4,20000), (66465,193,441,4,20000)
]
HIGH = [
    (86000,41,89,10,20000)
]


def above(x, k=52):
    return Q(int(x*2**k)+1,2**k)


def pow2(x):
    """Upper bound 2^x. Keep the Taylor argument small."""
    y = Q(int(abs(x)*2**46),2**46)
    if x<0:
        return above(old.negpow(y)[1])
    return above(1/old.negpow(y+Q(1,2**46))[0])


def radical(x, j, k):
    """Upper bound x^(j/k) for x positive and j nonnegative."""
    require(x>0 and k>0 and j>=0, "positive base")
    return old.root_floor(x**j,k)+Q(1,2**56)


def geom(up, first, last):
    x,yx = X
    require(all(0<a<b for a,b in (up,first,last)), "directions")
    u,yu = old.circle_pair(*up)
    W = 2*(u+yu)
    lam = 4*(1-yu)/W
    require(0<lam<1, "inner rectangle")
    v,w,s = u,yu,1
    g = []
    for j,delta,vec in ((4,4,first),(9,5,last)):
        c,yc = old.circle_pair(*vec)
        length = delta*W/(62*(c+yc))
        v,w,s = v+length*c,w+length*yc,s+length
        require(2*(v+w)==(1+Q(j,31))*W, "width")
        z = 4*(s-old.root_above(v*v+w*w,2))/W
        require(0<z<=4*(s-x*v-yx*w)/W, "wire saving")
        g.append(Q(int(z*2**46),2**46))
    d = 4*(s-x*v-yx*w)/W
    return pow2(-lam),d,g


def bonuses(g,n):
    return [1/pow2(-Q(31,j)*n*w) for j,w in zip((4,9),g)]


def inner(r, bonus):
    require(0<=r<1, "first probability")
    return 1/old.root_floor((1-r+r*bonus)**4,31),1/old.root_floor((1-r)**4,31)


def left(g,p1,p2,J):
    theta=Q(J,200)
    require(0<p2<1 and 0<theta<1, "outer probability")
    A,B = inner(p1,bonuses(g,103)[0])
    first = above(A*radical((1-theta)/(1-p2),9,31))
    last = above(pow2(-103*g[1])*radical(theta/p2,9,31))
    bound = old.root_floor(first**(200-J)*last**J,200)+Q(1,2**56)
    return bound,above(B/old.root_floor((1-p2)**9,31))


def right(g,profile):
    low,high = bonuses(g,104)
    out = []
    for t,s in profile:
        r,p = Q(t,100000),Q(s,100000)
        require(0<=p<1, "second probability")
        a,b = inner(r,low)
        v = (1-p)*old.root_floor(1/a**31,9)+p*high
        out.append((above(1/old.root_floor(v**9,31)),above(b/old.root_floor((1-p)**9,31))))
    require(1<=len(out)<=25, "profile size")
    return out+[out[-1]]*(25-len(out))


def coeffs(row,lo,hi,prof,prof24):
    _,up,first,last,i,j,J,v0,r0,profile = row
    v,r = Q(v0,100000),Q(r0,100000)
    require(v>0 and r>=0, "tilts")
    q,d,g = geom(up,first,last)
    a,b = left(g,Q(i,100000),Q(j,100000),J)
    L = []
    for k in range(26):
        w = sum(c[k]*q**(n-k) for n,c in prof.items() if n and c[k])
        z = b*w+(a*pow2(-r) if k==0 else 0)
        L.append(z*v**k*pow2(r*hi*Q(25-k,25)))

    e = lo*Q(J,200)
    ab = right(g,profile)
    R = []
    for k in range(25):
        w = sum(c[k]*q**(n-k) for n,c in prof24.items() if n and c[k])
        z = 0
        for h in range(25-k):
            A,B = ab[h]
            z += comb(24-k,h)*e**h*(1-e)**(24-k-h)*(B*w+(A if k==0 else 0))
        R.append(z/v**k)
    return [L,R],d


def base(row,prof,prof24):
    _,i,j,k,h = row
    require(h>0, "tilt")
    q,d,A,B = old.deep_factors(i,j,k,*X)
    fs = []
    for a,b,pr,p,v in zip(A,B,[prof,prof24],[25,24],[Q(h,20000),Q(20000,h)]):
        fs.append([v**k*sum(row[k]*q**(n-k)*(b if n else a)
                   for n,row in pr.items() if row[k]) for k in range(p+1)])
    return fs,d


def batch(rows,begin,end,calc):
    require(rows and rows[0][0]==begin, "first endpoint")
    edges = [(a,100000) for a,*_ in rows]+[end]
    pieces = 0
    for row,L,H in zip(rows,edges,edges[1:]):
        require(L[0]*H[1]<H[0]*L[1], "ordered endpoints")
        raw,d = calc(row)
        scale = 2**60
        fs = [[int(scale*z)+1 for z in f] for f in raw]
        J = above(10144*(RHO+d),46)
        bound = int(old.negpow(J)[0]*2**1642*scale**(3*49))
        require(bound>0, "scale")
        pieces += old.prove_pair(fs,bound,L,H)
    return pieces


def proof(prof,prof24):
    x,yx = X
    b,yb = old.circle_pair(203,771)
    c = ((1-b)*RHO/2-2*(1-x*b-yx*yb))/(3*(1+b))
    require(c==Q(6029178798117061,694355604957812500), "exact bound")
    print("T with neighbor counts",c,float(c))
    require(c>Q(8683128,10**9), "rounded bound")
    def plain(row):
        return base(row,prof,prof24)
    start,end = 68900,86000
    total = batch(LOW,0,(start,100000),plain)+batch(HIGH,end,(1,0),plain)
    bands=0
    count=len(LOW)+len(HIGH)
    prev=0
    for a,b,rows in json.loads(file.read_text()):
        require(prev==a<b<=1000, "neighbor bands")
        prev=b
        bands+=1
        count+=len(rows)
        total+=batch(rows,start,(end,100000),
                     lambda row: coeffs(row,Q(a,1000),Q(b,1000),prof,prof24))
    require(prev==1000, "last neighbor band")
    require((bands,count,total)==(10,51,73), "cover totals")
    print("Bands, rows, certified pieces",bands,count,total)


if __name__=="__main__":
    proof(old.fixed_profile(),old.fixed_profile(old.MARKED_24))
    print("PASS")
