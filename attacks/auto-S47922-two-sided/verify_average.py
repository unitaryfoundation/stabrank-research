"""Finite arithmetic for AVERAGE.md. Requires the three earlier verifiers."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json

import verify_tilts as base

old, prior = base.old, base.prior
require, pow2, above = old.require, prior.pow2, prior.above
FILE = Path(__file__).with_name("average.json")
RHO = Q(161730885,10**9)
X = old.circle_pair(1142,3961)
U = 10**6
F = Q(24,25)
ALPHA = Q(17,56)
L2 = Q(69314718055994,10**14)
H2 = Q(69314718055995,10**14)
INV = Q(14427,10000)
GRID = 1<<52
SCALE = 1<<60


def down(x):
    require(x>=0, "floor")
    return Q(int(x*GRID), GRID)


def log_lower(x):
    """Lower bound on the binary log by squaring down on a fixed grid."""
    require(x>0, "positive log input")
    a,b = x.numerator,x.denominator
    j = a.bit_length()-b.bit_length()
    if j>=0:
        b <<= j
    else:
        a <<= -j
    if a<b:
        j-=1
        a*=2
    u = (a << 64)//b
    require(1<<64 <= u < 2<<64, "normalized input")
    for _ in range(48):
        u = (u*u) >> 64
        j *= 2
        if u >= 2<<64:
            j += 1
            u >>= 1
    return Q(j,1<<48)


def coin(n,p):
    """Binomial probabilities."""
    a,b = p.numerator,p.denominator
    return [Q(comb(n,i)*a**i*(b-a)**(n-i), b**n) for i in range(n+1)]


def integrate(values, p):
    return sum(a*b for a,b in zip(values,coin(len(values)-1,p)))


def divide(values,p):
    """Bernstein coefficients of (f(x)-f(p))/(x-p)."""
    n = len(values)-1
    v = integrate(values,p)
    out = [Q(0)]*(n+1)
    for j in range(n,0,-1):
        out[j-1] = (n*(values[j]-v)+(n-j)*p*out[j])/(j*(1-p))
    require(p*out[0]==v-values[0], "Bernstein division")
    return v,out[:-1]


def taylor(values,p):
    if len(values)==1:
        return values[0],Q(0),[]
    f,d1 = divide(values,p)
    df,d2 = divide(d1,p)
    return f,df,d2


def layers(n,profile,g):
    """Left A,B charges, and the two inputs to the final right selection."""
    require(1<=len(profile)<=129-n, "length")
    out=[]
    powers=[1/pow2(-Q(56,j)*n*z) for j,z in zip(base.SIZES,g)]
    for row in profile:
        a=b=Q(1)
        require(len(row)==4 and all(0<=v<U for v in row), "profile")
        for j,v,w in zip(base.SIZES,row,powers):
            p=Q(v,U)
            c=down((1-p)*base.below(1/a,56,j))
            e=down(p*w)
            a=above(1/base.below(c+e,j,56))
            b=above(b/base.below(1-p,j,56))
        out.append((a,b,c,e))
    return out+[out[-1]]*(129-n-len(out))


def left_terms(profile,g,theta,p,r,v,q,marks,anchors):
    layers_l=layers(103,profile,g)
    # The prior is sampled before the left choices using the returned marks.
    first=above(pow2(-103*g[-1])/base.below(p/theta,17,56))
    non=above(1/base.below(1-p,17,56))
    coin0=base.below((1-p)/(1-theta),17,56)
    shift=pow2(-r)
    u,w=theta.numerator,theta.denominator
    zero=[]
    rest=[]
    for a,b,_,_ in layers_l:
        other=above(a/coin0)
        val=base.below(1/first,u,w)*base.below(1/other,w-u,w)
        zero.append(above(shift/val))
        rest.append(above(b*non))
    require(all(x>=y for x,y in zip(zero,zero[1:])), "zero order")
    require(all(x<=y for x,y in zip(rest,rest[1:])), "nonzero order")
    f0,d0,e0=taylor(zero,anchors[0])
    require(d0<=0,"zero derivative")
    poly=[]
    derivative=[]
    # Common Bernstein degree 23 for all quadratic remainders.
    rem=[[] for _ in range(24)]
    for b,wt in enumerate(prior.weights(q,25,marks)):
        z=above(wt*v**b)
        m,dm,rr=taylor(rest[:26-b],anchors[1])
        require(dm>=0,"nonzero derivative")
        poly.append(above(z*m+(f0 if b==0 else 0)))
        derivative.append(z*dm)
        if b>=24:
            continue
        # Degree elevation by multiplication by (x+(1-x))^b.
        for j in range(24):
            height=sum(rr[i]*comb(23-b,i)*comb(b,j-i)
                       for i in range(max(0,j-b),min(23-b,j)+1))/comb(23,j)
            rem[j].append(z*height)
    return poly,d0,derivative,max(Q(0),max(e0)),rem


def right_terms(profile,g,theta,r,v,q,marks,anchors,slots,C,lo,hi):
    z=(lo+hi)/2
    surcharge=INV*(hi-lo)**2/(8*min(lo*(1-lo),hi*(1-hi)))
    layers_r=layers(104,profile,g)
    zero=[]
    rest=[]
    # Enclosures of H for each possible k on a zero right block.
    features=[[],[]]
    for k in range(25):
        probabilities=coin(k,theta)
        a=b=Q(0)
        x=y=Q(0)
        for s,wt in enumerate(probabilities):
            _,nr,c,e=layers_r[s]
            h0,h1=(k-s)/(1-theta),Q(24-k)
            movement=slots[0]*h0+slots[1]*h1
            e=down(e/pow2(movement/ALPHA))
            require(c>0 and (e>0 or profile[min(s,len(profile)-1)][-1]==0),
                    "right proposal")
            a-=wt*ALPHA*log_lower(c+e)
            b-=wt*log_lower(1/nr)
            beta=e/(c+e)
            x+=wt*h0*down(beta)
            y+=wt*h1*down(beta)
        zero.append(pow2(a))
        rest.append(pow2(b))
        for i,t in enumerate((x,y)):
            low=down(t/C[i])
            high=above((t+Q(24,GRID))/C[i])
            features[i].append((low,high))
    z_a,z_b=(u*y for u,y in zip(slots,anchors))
    steps=[pow2((r/25+z_b-z_a)*k) for k in range(25)]
    p0=[u*w for u,w in zip(steps,zero)]
    p1=[u*w for u,w in zip(steps,rest)]
    zparts=[above(u*v0*pow2(24*(surcharge-z_b))) for u,v0 in zip(p0,coin(24,z))]
    poly=[]
    for b,wt in enumerate(prior.weights(q,24,marks)):
        term=integrate(p1[:25-b],z)*wt*pow2((surcharge-z_b)*(24-b))/v**b
        poly.append(above(term)+(sum(zparts) if b==0 else 0))
    return poly,features,zparts


def row_data(row,lo,hi,prof,prof24):
    _,mode,stamp,line=row
    require(mode==2 and 0<lo<hi<1 and 0<stamp<10**5, "joint row")
    angles,j,V,P,R,pr,pl,dual,centers=line
    theta=Q(j,1000)
    v,p,r=Q(V,U),Q(P,U),Q(R,U)
    require(v>0 and 0<p<1 and 0<theta<1, "first selection")
    t,z=Q(stamp,10**5),(lo+hi)/2
    anchors=[Q(c,U) for c in centers]
    slots=[Q(g,10**7) for g in dual]
    require(len(anchors)==len(slots)==2 and all(0<a<1 for a in anchors), "center")
    C=[24*b/(1+t*t) for b in (z,1-z)]
    q,d,g=base.geometry(angles)
    left=left_terms(pl,g,theta,p,r,v,q,prof,anchors)
    right=right_terms(pr,g,theta,r,v,q,prof24,anchors,slots,C,lo,hi)
    return d,C,slots,anchors,left,right


def poly(f,t):
    ans=Q(0)
    for y in reversed(f):
        ans=ans*t+y
    return ans


def ratio(f,g,a,b):
    """Enclose f/g using the residual after subtracting a constant ratio."""
    center=down(poly(f,(a+b)/2)/poly(g,(a+b)/2))
    diff=[c-center*d for c,d in zip(f,g)]
    pos=[max(0,u) for u in diff]
    neg=[min(0,u) for u in diff]
    z=poly(pos,a)+poly(neg,b)
    u=poly(pos,b)+poly(neg,a)
    return center+z/poly(g,a if z<0 else b),center+u/poly(g,b if u<0 else a)


def correction(data,lo,hi,t0,t1):
    _,C,slots,anchors,left,right=data
    f,d0,df,zero_curve,rem=left
    r,features,parts=right
    f0,f1,r0,r1=poly(f,t0),poly(f,t1),poly(r,t0),poly(r,t1)
    positive=ratio(df,f,t0,t1)
    main=Q(0)
    for i in (0,1):
        # h*p is the observed mean. h accounts for the band and the t interval.
        a=24*(lo if not i else 1-hi)/(1+t1*t1)/C[i]
        b=24*(hi if not i else 1-lo)/(1+t0*t0)/C[i]
        a,b=down(a),above(b)
        require(0<a<=b, "normalization")
        h0,h1=zip(*features[i])
        low=down(sum(x*w for x,w in zip(h0,parts))/r1)
        high=above(sum(x*w for x,w in zip(h1,parts))/r0)
        # MGF estimate with tilt c times the difference of the means.
        c=1+i
        moment=Q(0)
        for x,u in zip(h1,parts):
            y=c*b*x
            moment+=u*(pow2(y*INV)-1-y)
        kappa=Q(34 if not i else 66,100)*(c-moment/(r0*b*b))
        # The zero contribution is constant in t. For the other curve
        # we bound positive and negative coefficients at opposite ends.
        if not i:
            slope=d0/f0,d0/f1
            cap=zero_curve
        else:
            slope=positive
            cap=max([Q(0)]+[poly([max(0,x) for x in g],t1)
                        +poly([min(0,x) for x in g],t0) for g in rem])
        curve=above(F*cap/f0)
        margin=kappa*a*a-curve
        if margin<=0:
            return None
        D=above(max(high-a*anchors[i],b*anchors[i]-low))
        E=above(max(abs(F*x-L*slots[i]*C[i]*y)
                    for x in slope for L in (L2,H2) for y in (a,b)))
        penalty=(E*E/4+kappa*b*D*E+kappa*curve*D*D)/margin
        main+=above(penalty)
    return main


def joint(data,lo,hi,L,H,depth=0):
    a,b=Q(*L),Q(*H)
    upper=correction(data,lo,hi,a,b)
    if upper is not None:
        d=data[0]
        # Squared polynomial ratio. The cost correction uses natural logs.
        target=above(10144*(RHO+d)+50*INV*upper,46)
        bound=int(2**1642*SCALE**147/pow2(target))
        fs=[[int(x*SCALE)+1 for x in co] for co in (data[-2][0],data[-1][0])]
        if bound>0:
            try:
                prior.prove_both(fs,bound,L,H,depth=25)
                return 1
            except ArithmeticError as err:
                require(err.args[0]==("AM-GM bound",L,H), "unexpected ratio test")
    require(depth<16,("joint estimate",lo,hi,L,H,upper))
    mid=(a+b)/2
    md=mid.numerator,mid.denominator
    return joint(data,lo,hi,L,md,depth+1)+joint(data,lo,hi,md,H,depth+1)


def proof(prof,prof24):
    x,y=X
    b,yb=old.circle_pair(253,961)
    c=((1-b)*RHO/2-2*(1-x*b-y*yb))/(3*(1+b))
    print("T exponent",c,float(c))
    require(c==Q(3262437233994228721,375678374673900000000) and
            c>Q(868412305,10**11), "exponent")
    require(old.exp_interval(L2)[1]<2<old.exp_interval(H2)[0] and
            L2*INV>1,"log bounds")
    base.X,base.RHO=X,RHO
    start,end=68900,86000
    total=0
    low=prior.LOW[:-1]+[(65500,13,30,4,20000),(67400,193,441,4,20000)]
    for rows,lo,hi in [(low,0,(start,10**5)),(prior.HIGH,end,(1,0))]:
        for row,L,H in base.intervals(rows,lo,hi):
            total+=base.pieces(*base.tail(row,prof,prof24),L,H)
    print("tail pieces",total)
    prev=bands=count=paired=tests=0
    for a,b,rows in json.loads(FILE.read_text()):
        require(a==prev and a<b<=1000, ("band",a,b))
        prev=b
        bands+=1
        lo,hi=Q(a,1000),Q(b,1000)
        for row,L,H in base.intervals(rows,start,(end,10**5)):
            j,mode,stamp,line=row
            count+=1
            if mode==2:
                paired+=1
                tests+=1
                data=row_data(row,lo,hi,prof,prof24)
                total+=joint(data,lo,hi,L,H)
            else:
                require(mode in (0,1) and stamp==0,"one-return test")
                for fs,d in base.one_row([j,*line],lo,hi,mode,prof,prof24):
                    tests+=1
                    total+=base.pieces(fs,d,L,H)
        print(a,b,bands,count,paired,tests,total,flush=True)
    require(prev==1000,"coverage")
    print("bands, middle rows, joint rows, tests and interval pieces",
          bands,count,paired,tests,total)


if __name__=="__main__":
    proof(old.fixed_profile(),old.fixed_profile(old.MARKED_24))
    print("PASS")
