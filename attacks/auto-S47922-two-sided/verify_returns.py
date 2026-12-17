"""Check the return marks in Section 18 by rational arithmetic."""
import json
from pathlib import Path
from math import comb, isqrt
from fractions import Fraction as Q

import verify as old

require = old.require
file = Path(__file__).with_name("backedges.json")
X = old.circle_pair(1010,3503)
RHO = Q(16173101,10**8)

LOW = [
    (0,307,1058,0,24131), (11729,118,377,0,20600),
    (24067,21,61,1,20000), (34940,107,284,2,20000),
    (44870,142,353,2,20000), (53890,103,246,3,20000),
    (61100,123,289,3,20000), (61550,131,305,4,20000), (66465,193,441,4,20000)
]
HIGH = [
    (86000,41,89,10,20000)
]


def above(x, k=52):
    return Q(int(x*2**k)+1,2**k)


# Upper endpoints of 2^(1/2^j) on a fixed dyadic grid.
P = 1<<62
ROOTS = [2*P]
for _ in range(48):
    ROOTS.append(isqrt(P*ROOTS[-1])+1)


def pow2(x):
    """Round the exponent up before multiplying positive upper bounds."""
    a,b = divmod(-(-x*2**48//1),2**48)
    u = P
    for i in range(48):
        if (b>>i)&1:
            u = (u*ROOTS[48-i]+P-1)//P
    return Q(u,P)*Q(2)**a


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


def two_steps(profile,g,n):
    # This constructs an actual second-step selection fraction u.
    f,h = bonuses(g,n)
    out = []
    for i,j in profile:
        p = Q(j,100000)
        require(0<=p<1, "second probability")
        a,b = inner(Q(i,100000),f)
        low = (1-p)*old.root_floor(1/a**31,9)
        high = p*h
        u = high/(low+high)
        A = above(1/old.root_floor((low+high)**9,31))
        B = above(b/old.root_floor((1-p)**9,31))
        out.append((A,B,u))
    require(1<=len(out)<=129-n, "profile length")
    return out+[out[-1]]*(129-n-len(out))


def avg(n,e,L):
    return sum(comb(n,s)*e**s*(1-e)**(n-s)*L[s] for s in range(n+1))


def weights(q,z,pr):
    return [sum(c[k]*q**(n-k) for n,c in pr.items() if n and c[k])
            for k in range(z+1)]


def cases(row,lo,hi,prof,prof24):
    _,up,first,last,i,j,J,v0,r0,rprof,lprof,m0,h0 = row
    theta,p,v,r,y,h = Q(J,200),Q(j,100000),Q(v0,100000),Q(r0,100000),Q(m0,100000),Q(h0,100000)
    require(0<theta<1 and 0<p<1 and v>0 and r>=0, "left choices")
    require(0<=y<1 and h>=0, "return choices")
    e = theta*lo
    q,d,g = geom(up,first,last)
    x,z = weights(q,25,prof),weights(q,24,prof24)
    A,B,bet = zip(*two_steps(rprof,g,104))
    C,D,_ = zip(*two_steps(lprof,g,103))
    a,b = inner(Q(i,100000),bonuses(g,103)[0])
    def at_left(u):
        early = above(u*radical((1-theta)/(1-p),9,31))
        late = above(pow2(-103*g[1])*radical(theta/p,9,31))
        t = old.root_floor(early**(200-J)*late**J,200)+Q(1,2**56)
        return above(t*pow2(-r))
    common = above(1/old.root_floor((1-p)**9,31))
    good0,bad0 = at_left(avg(25,y,C)),at_left(a)
    good,bad = [],[]
    for k in range(26):
        coeff = common*x[k]
        scale = v**k*pow2(hi*r*Q(25-k,25))
        good.append(scale*(coeff*avg(25-k,y,D)+(good0 if k==0 else 0)))
        bad.append(scale*(coeff*b+(bad0 if k==0 else 0)))
    dec = [a*pow2(-h*(24-s)*bet[s]) for s,a in enumerate(A)]
    g0,b0 = avg(24,e,A),avg(24,e,dec)
    rg,rb = [],[]
    for k in range(25):
        both = z[k]*avg(24-k,e,B)
        rg.append((both+(g0 if k==0 else 0))/v**k)
        tilt = pow2(h*y*(1-e)*(24-k))
        rb.append(tilt*(both+(b0 if k==0 else 0))/v**k)
    return [good,rg],[bad,rb],d


def base(row,prof,prof24):
    _,i,j,k,h = row
    require(h>0, "tilt")
    q,d,A,B = old.deep_factors(i,j,k,*X)
    fs = []
    for a,b,pr,p,v in zip(A,B,[prof,prof24],[25,24],[Q(h,20000),Q(20000,h)]):
        fs.append([v**k*sum(row[k]*q**(n-k)*(b if n else a)
                   for n,row in pr.items() if row[k]) for k in range(p+1)])
    return fs,d


def prove_both(fs,bound,L,H,depth=0):
    # Weighted AM-GM combines the two ratios before taking a maximum.
    # After homogenization both numerators have degree 50.
    f,g = fs
    u,v = (a+b for a,b in zip(L,H))
    def value(p):
        return sum(c*u**i*v**(len(p)-1-i) for i,c in enumerate(p))
    # Round the two reference weights to positive integers.
    a,b = value(f)**2,value(g)**2*(u*u+v*v)
    t = max(a,b).bit_length()-40
    if t>0:
        a,b = (a>>t)+1,(b>>t)+1
    h = old.integer_product(f,f)
    j = old.integer_product(g,g)
    p = [24*b*x+25*a*(y+z) for x,y,z in zip(h,[0,0]+j,j+[0,0])]
    den = [comb(25,i//2) if i%2==0 else 0 for i in range(51)]
    P,D = old.pullback(p,L,H),old.pullback(den,L,H)
    require(min(D)>0 and a>0 and b>0, "positive AM-GM weights")
    z = max((x*2**60)//y+1 for x,y in zip(P,D))
    if a**24*b**25*z**49 < bound*(49*a*b)**49:
        return 1
    require(depth<25,("AM-GM bound",L,H))
    md = u,v
    lo,hi = tuple(2*i for i in L),tuple(2*i for i in H)
    return prove_both(fs,bound,lo,md,depth+1)+prove_both(fs,bound,md,hi,depth+1)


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
        pieces += prove_both(fs,bound,L,H)
    return pieces


def proof(prof,prof24):
    x,yx = X
    b,yb = old.circle_pair(451,1713)
    c = ((1-b)*RHO/2-2*(1-x*b-yx*yb))/(3*(1+b))
    require(c==Q(81071435371455282449,9336132175749600000000), "exact bound")
    print("T with return marks",c,float(c))
    require(c>Q(86836212,10**10), "rounded bound")
    def plain(row):
        return base(row,prof,prof24)
    start,end = 68900,86000
    total = batch(LOW,0,(start,100000),plain)+batch(HIGH,end,(1,0),plain)
    print("Plain pieces",total)
    prev=bands=count=0
    for a,b,rows in json.loads(file.read_text()):
        require(a==prev and a<b<=1000 and rows, ("band",a,b))
        prev=b
        bands+=1
        count+=len(rows)
        data=[(row[0],*cases(row,Q(a,1000),Q(b,1000),prof,prof24)) for row in rows]
        for j in (1,2):
            total+=batch(data,start,(end,100000),lambda t:(t[j],t[3]))
    require(prev==1000 and (bands,count,total)==(20,179,373), "coverage")
    print("Bands, additional rows, all certified pieces",bands,count,total)


if __name__=="__main__":
    proof(old.fixed_profile(),old.fixed_profile(old.MARKED_24))
    print("PASS")
