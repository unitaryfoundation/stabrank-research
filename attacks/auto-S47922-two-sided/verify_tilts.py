"""Check the four-step calculation in TILTS.md using rational arithmetic."""
import json
from fractions import Fraction as Q
from math import comb
from pathlib import Path

import verify as old
import verify_returns as prior

require = old.require
above, pow2 = prior.above, prior.pow2
X = old.circle_pair(2688,9323)
RHO = Q(161730970,10**9)
DATA = Path(__file__).with_name("tilts.json")
SIZES = (3,6,9,17)
U = 100000
P = 2**51


def below(x,j,k):
    """Positive lower bound on x^(j/k), checked by integer powers."""
    require(x>0 and j>0 and k>0, "root data")
    w = x.numerator**j * P**k // x.denominator**j
    # Floating point supplies the starting candidate only.
    z = int(float(x)**(j/k)*P)
    while z**k>w:
        z-=1
    while (z+1)**k<=w:
        z+=1
    require(0<z and z**k<=w<(z+1)**k, "verified floor")
    return Q(z,P)


def geometry(vec):
    require(len(vec)==5 and all(0<i<j for i,j in vec), "angles")
    x,y = X
    u,v = old.circle_pair(*vec[0])
    W = 2*(u+v)
    lam = 4*(1-v)/W
    require(0<lam<1, "swap charge")
    s,i0 = Q(1),0
    g = []
    for i,h in zip(SIZES,vec[1:]):
        a,b = old.circle_pair(*h)
        length = (i-i0)*W/(112*(a+b))
        u,v,s = u+a*length,v+b*length,s+length
        require(2*(u+v)==(1+Q(i,56))*W,"relative width")
        r = 4*(s-old.root_above(u*u+v*v,2))/W
        require(0<r<=4*(s-u*x-v*y)/W,"saving")
        g.append(Q(int(r*2**46),2**46))
        i0 = i
    return pow2(-lam), 4*(s-u*x-v*y)/W,g


def factors(n,profile,g):
    bonuses = [1/pow2(-Q(56,i)*n*r) for i,r in zip(SIZES,g)]
    out = []
    require(1<=len(profile)<=129-n,"profile length")
    for row in profile:
        require(len(row)==4 and all(0<=v<U for v in row),"probabilities")
        a,b = Q(1),Q(1)
        for i,t,H in zip(SIZES,row,bonuses):
            if t==0:
                ratio = Q(0)
                continue
            p = Q(t,U)
            c = (1-p)*below(1/a,56,i)
            d = p*H
            a = above(1/below(c+d,i,56))
            b = above(b/below(1-p,i,56))
            ratio = d/(c+d)
        out.append((a,b,ratio))
    return out+[out[-1]]*(129-n-len(out))


def one_row(row,lo,hi,exact,prof,prof24,with_trials=False):
    _,angles,J,V,N,R,profile,levels = row
    theta,v,p,r = Q(J,400),Q(V,U),Q(N,U),Q(R,U)
    require(0<theta<1 and 0<p<1 and v>0 and levels,"first selection")
    require(exact in (0,1),"selection mode")
    if exact:
        z0,z1 = lo*theta,hi*theta
        require(0<z0<z1<1,"interior band")
        e = (z0+z1)/2
        cost = Q(14427,10000)*(z1-z0)**2/(8*min(z0*(1-z0),z1*(1-z1)))
        tilt,shift = r/(25*theta),Q(0)
    else:
        require(r>=0,"upper band bound")
        e,cost,tilt,shift = lo*theta,Q(0),Q(0),r*hi
    q,d,g = geometry(angles)
    left = prior.weights(q,25,prof)
    right = prior.weights(q,24,prof24)
    A,B,bet = zip(*factors(104,profile,g))
    prev = None
    for ret,H,lprof in levels:
        y,h = Q(ret,U),Q(H,U)
        require(0<=y<1 and h>=0,"return case")
        if prev is None:
            require(h==0,"top return case")
            prev = 0
        else:
            require(y<=prev,"ordered return levels")
        C,D,_ = zip(*factors(103,lprof,g))
        a = above(prior.avg(25,y,C)/below((1-p)/(1-theta),17,56))
        b = above(pow2(-103*g[-1])/below(p/theta,17,56))
        zero = above(pow2(-r)/below_product(a,b,J))
        nonzero = above(1/below(1-p,17,56))
        l,z = [],[]
        for k in range(26):
            h0 = left[k]*nonzero*prior.avg(25-k,y,D)+(zero if k==0 else 0)
            l.append(h0*v**k*pow2(shift*Q(25-k,25)))

        # Fold the first tilt into each occurrence of a designated position.
        gain = tilt-(h*prev if exact else 0)
        price = cost+(h*prev if exact else h*prev*(1-e))
        M = [b*pow2(gain*s) for s,b in enumerate(B)]
        Z = [a*pow2(gain*s-h*(24-s)*bet[s]) for s,a in enumerate(A)]
        for k in range(25):
            h0 = right[k]*prior.avg(24-k,e,M)+(prior.avg(24,e,Z) if k==0 else 0)
            z.append(h0*pow2(price*(24-k))/v**k)
        if with_trials:
            yield [l,z],d,q,[(y,D),(e,M)]
        else:
            yield [l,z],d
        prev = y
    require(prev==0,"last return level")


def below_product(a,b,J):
    # A lower bound on a^(-(400-J)/400) b^(-J/400).
    return below(1/a,400-J,400)*below(1/b,J,400)


def tail(row,prof,prof24):
    _,i,j,k,h = row
    require(h>0,"tail tilt")
    q,d,A,B = old.deep_factors(i,j,k,*X)
    fs = []
    for a,b,pr,p,v in zip(A,B,[prof,prof24],[25,24],[Q(h,20000),Q(20000,h)]):
        fs.append([v**k*sum(line[k]*q**(n-k)*(b if n else a)
                   for n,line in pr.items() if line[k]) for k in range(p+1)])
    return fs,d


def pieces(raw,d,L,H):
    scale = 2**60
    fs = [[int(scale*z)+1 for z in f] for f in raw]
    target = above(10144*(RHO+d),46)
    bound = int(old.negpow(target)[0]*2**1642*scale**(3*49))
    require(bound>0,"scale")
    return prior.prove_both(fs,bound,L,H)


def intervals(rows,begin,end):
    require(rows and rows[0][0]==begin,"first endpoint")
    edges = [(a,U) for a,*_ in rows]+[end]
    for row,L,H in zip(rows,edges,edges[1:]):
        require(L[0]*H[1]<H[0]*L[1],"ordered endpoints")
        yield row,L,H


def proof(prof,prof24):
    x,yx = X
    b,yb = old.circle_pair(471,1789)
    c = ((1-b)*RHO/2-2*(1-x*b-yx*yb))/(3*(1+b))
    print("T exponent",c,float(c))
    require(c==Q(626339482034589597961,72127233632220000000000),"exponent")
    require(c>Q(868381401,10**11),"decimal lower bound")
    require(old.exp_interval(Q(69314718,10**8))[1]<2 and
            69314718*14427>10**12,"binary entropy conversion")
    start,end = 68900,86000
    total = 0
    for rows,lo,hi in [(prior.LOW,0,(start,U)),(prior.HIGH,end,(1,0))]:
        for row,L,H in intervals(rows,lo,hi):
            total+=pieces(*tail(row,prof,prof24),L,H)
    print("tail pieces",total)
    prev=bands=count=tests=0
    for a,b,mode,rows in json.loads(DATA.read_text()):
        require(a==prev and a<b<=1000,("band",a,b))
        prev=b
        bands+=1
        for row,L,H in intervals(rows,start,(end,U)):
            count+=1
            for fs,d in one_row(row,Q(a,1000),Q(b,1000),mode,prof,prof24):
                tests+=1
                total+=pieces(fs,d,L,H)
    require(prev==1000 and (bands,count,tests,total)==(26,222,699,715),"coverage")
    print("bands, middle rows, cases, all interval pieces",bands,count,tests,total)


if __name__=="__main__":
    proof(old.fixed_profile(),old.fixed_profile(old.MARKED_24))
    print("PASS")
