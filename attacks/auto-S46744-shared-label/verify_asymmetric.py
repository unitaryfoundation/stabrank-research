"""Certificate for the asymmetric estimates in SMALL.md. Standard library.

All logarithms, square roots and exponentials use directed rational
bounds. The five resource columns at b=3 include two Koszul bounds
and the Clifford bound from verify_small.py.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import isqrt, comb

from verify_small import check, ceiling, cliff


def down_log(x):
    x = Q(x)
    check(x>0, "logarithm")
    e = x.numerator.bit_length()-x.denominator.bit_length()
    if x<Q(2)**e:
        e-=1
    scale = 1<<144
    v = int(x*scale/Q(2)**e)
    # Successive squaring with downward rounding gives a lower bound.
    for _ in range(60):
        v = v*v//scale
        e *= 2
        if v>=2*scale:
            v//=2
            e+=1
    return Q(e,1<<60)


def lg(x):
    return -down_log(1/Q(x))


def sqrt_bounds(x):
    p = 1<<80
    z = isqrt(int(x*p*p))
    return Q(z,p),Q(z+1,p)


def exp_hi(x):
    # Round the argument up and bound the tail after term 24.
    X = 10**13
    v = Q(ceiling(x*X),X)
    check(abs(v)<=4,"exponential range")
    if v<0:
        w=total=Q(1)
        for i in range(1,25):
            w *= -v/i
            total+=w
        return Q(ceiling(X/total),X)
    w=total=Q(1)
    for i in range(1,25):
        w *= v/i
        total+=w
    return Q(ceiling(X*(total+w*v/(25-v))),X)


LN0,LN1 = Q(".69314718055"),Q(".69314718057")
log_series = 2*sum(Q(1,(2*j+1)*3**(2*j+1)) for j in range(20))
check(LN0<log_series<log_series+Q(3,3**41)<LN1,"natural logarithm of 2")
a0,a1 = down_log(Q(4,3)),lg(Q(4,3))
c0,c1 = Q(".0656263017"),Q(".0656263018")
check(c0<a0-Q(1,2)+1/(16*a1)<=a1-Q(1,2)+1/(16*a0)<c1,"target")
H = Q(1,8)
Z = [Q(x,1000) for x in (125,160,200,250,300,347)]
# Nonnegative combinations of resource columns, in units of 1/10000.
# The first row is the last Bernstein coefficient. Others follow Z.
DUAL = {
 1: [(6823,3131),(6829,3120),(7315,2599),(7852,2013),(8492,1301),
     (9095,614),(9624,3)],
 2: [(5728,2092,2095),(5728,2038,2131),(6303,1627,1902),
     (6963,1198,1583),(7787,724,1108),(8606,320,562),(9369,3,3)],
 3: [(4737,1378,540,3,3304),(4734,1261,476,3,3455),
     (5372,958,541,3,2955),(6134,665,558,3,2338),
     (7131,373,483,3,1534),(8176,153,291,3,729),(9207,3,3,3,3)]
}


def dot(x,y):
    check(len(x)==len(y),"resource dimension")
    return sum(a*b for a,b in zip(x,y))


def cost(b,p,q):
    if b==1:
        return (p,q)
    if b==2:
        return (p,q,Q(1 if p*q==1 else 3 if p==q else '1.5'))
    if p>q:
        x,y,i,j,h = cost(b,q,p)
        return (y,x,j,i,h)
    # Directed ranks after reducing A to five dimensions.
    if p==1:
        i = 4 if q==1 else 5
        j = 10-comb(max(0,5-q),2)
    else:
        i,j = 10,5*q
    # Use actual integral minors, in both orientations.
    h = Q(2*min(cliff(p,q,p*q==8),cliff(q,p,p*q==8)),1<<(p*q))
    return (p,q,Q(i,4),Q(j,4),h)


@lru_cache(None)
def parameters(b,p,q):
    m0,m1 = down_log(p*q)/(2*b),lg(p*q)/(2*b)
    check(0<=m0<=m1<=Q(1,2),"input dimensions")
    f0 = (1+c0-m1-sqrt_bounds((1+c1)*(1+c1-2*m0))[1])/2
    f1 = (1+c1-m0-sqrt_bounds((1+c0)*(1+c0-2*m1))[0])/2
    if p*q==2**b:
        # The square root equals a-1/(16a), and exp2(..)=(3/2)^b.
        check(a0>Q(1,4),"full square root")
        A = Q(3,2)**b
    else:
        exponent = b*(m1-c0+f1)
        A = exp_hi((LN1 if exponent>=0 else LN0)*exponent)
    check(4*f1<LN0,"nonnegative quadratic coefficient")
    D = b*(1-4*max(f0,0)/LN1)
    G = lg(Q(p,q))
    Gabs = lg(Q(max(p,q),min(p,q)))
    check(-3<=G<=Gabs<=3,"orientation")
    return A,G,Gabs,D


def bounds(b,p,q):
    A,G,Gabs,D = parameters(b,p,q)
    # Use an upper bound on gamma in the linear term and on its
    # absolute value in every term of degree at least two.
    U = A*(exp_hi(Gabs*H+D*H*H)+(G-Gabs)*H)
    return [U/(1+b*H*H)]+[
        A*exp_hi(G*h+D*h*h)/(1+b*h*h) for h in Z]


def endpoints(b,pairs,resources):
    check(Z[0]==H and Z[-1]>=LN1/2,"tail")
    check(max(y-x for x,y in zip(Z,Z[1:]))<=Q(1,20),"mesh")
    for row in DUAL[b]:
        check(min(row)>=0 and sum(row)<=9970,"dual budget")
    check(Q(997,1000)*(1+Q(b,1600))<1,"chord slack")
    for (p,q),v in zip(pairs,resources):
        for val,row in zip(bounds(b,p,q),DUAL[b]):
            check(10000*val<=dot(row,v),("endpoint",b,p,q,val,row))
    print("Endpoint inequalities",b,7*len(pairs))


# Leading and middle Bernstein coefficients. Every incomplete block
# uses an integer upper bound in units of 1/10^7. For complete blocks
# the two coefficients are exactly dyadic.
SCALE=10**7*16


def score(b,p,q,mid):
    A,G,_,_=parameters(b,p,q)
    return ceiling(SCALE*A*(1+(G*H/2 if mid else 0)))


def short(b,pairs,resources,mid):
    if b==1:
        d = (Q(19,32),Q(13,32)) if mid else (Q(1,2),Q(1,2))
    else:
        d = ((Q(15,32),Q(9,32),Q(1,4)) if mid else
             (Q(3,8),Q(3,8),Q(1,4)))
    check(sum(d)==1,"small budget")
    for (p,q),v in zip(pairs,resources):
        check(score(b,p,q,mid)<=SCALE*dot(d,v),"small leading score")


@lru_cache(None)
def local_upper(p,q,r):
    # Bound A(p,q) at every argument in [r,r+1/200] using
    # the tangent to the concave logarithm at the left endpoint.
    y=(2*r-1)**2/(4*r-1)
    slope = lg(p*q)-3*(1+c0)*(1-1/(4*r-1)**2)
    e = r*lg(p*q)-3*c0-3*(1+c0)*y+max(Q(0),slope)/200
    return exp_hi(e*(LN1 if e>0 else LN0))


def common_parameter(pairs,counts,k,mid):
    # A single r is used simultaneously in every summand.
    chosen=[(p,q,n) for (p,q),n in zip(pairs,counts) if n]
    for j in range(100,261):
        r=Q(j,200)
        z=sum(n*local_upper(p,q,r)*(1+(lg(Q(p,q))*H/2 if mid else 0))
              for p,q,n in chosen)
        check(z<=k,("shared parameter",chosen,k,r))
    # All log scores are decreasing beyond 1.3.
    check(3*(1+c0)*(1-1/(4*Q("1.3")-1)**2)>3,"tail slope")


def long(b,pairs,resources,mid):
    # A fractional bound with a small excess. The slack on the
    # incomplete blocks limits which multisets need an integer check.
    d = ((360049,184268,28126,0,436423) if mid else
         (271552,271552,0,0,465518))
    unit=10**6
    u=[score(b,p,q,mid) for p,q in pairs]
    v=[tuple(int(64*x) for x in row) for row in resources]
    check(all(all(64*x==y for x,y in zip(r,s))
              for r,s in zip(resources,v)),"resource scaling")
    slack=[dot(d,z)*SCALE-64*unit*price for z,price in zip(v,u)]
    check(min(slack)>=0 and min(slack[4:])>0,"fractional bound")
    cap=64*64*(sum(d)-unit)*SCALE
    check(5*min(slack[4:])>=cap,"partial pruning")
    # At least 87/26 per full block by the flattening-Clifford mixture.
    check(all(Q(7,26)*(f[0]+f[1])+Q(6,13)*f[4]>=Q(87,26)
              for f in resources[:4]),"complete cost")
    check(20*Q(87,26)>64,"full pruning")
    trials=[]
    def partial(start,tail,left):
        trials.append(tail)
        for i in range(start,len(v)):
            if slack[i]<left:
                partial(i,tail+(i,),left-slack[i])
    partial(4,(),cap)
    tails=[]
    for trial in trials:
        w=tuple(sum(v[i][j] for i in trial) for j in range(5))
        tails.append((trial,w,sum(u[i] for i in trial)))
    count=close=0
    for x,y,z,w in product(range(9),range(9),range(17),range(17)):
        if x+y+z+w>19:
            continue
        # The first two multiplicities cost 8 in one direction,
        # the last two cost 4 in one direction.
        m=(x,y,z,w)
        X,Y,Z,W,J=[dot(m,col) for col in zip(*v[:4])]
        if max(X,Y,Z,W,J)>4096:
            continue
        U=dot(m,u[:4])
        for tail,(x0,y0,z0,w0,j0),s in tails:
            k=(max(X+x0,Y+y0,Z+z0,W+w0,J+j0)+63)//64
            if k>64:
                continue
            count+=1
            if U+s>k*SCALE:
                close+=1
                counts=m+tuple(tail.count(i) for i in range(4,len(v)))
                common_parameter(pairs,counts,k,mid)
    print("Integer tests",mid,len(tails),count,close)


if __name__=="__main__":
    for b in (1,2,3):
        d=2**b
        pairs=sorted(((p,q) for p in range(1,d+1) for q in range(1,d//p+1)),
                     key=lambda t:(-t[0]*t[1],min(t),t[0]))
        resources=[cost(b,*pair) for pair in pairs]
        endpoints(b,pairs,resources)
        if b==3:
            check(pairs[:4]==[(1,8),(8,1),(2,4),(4,2)],"first four")
        for mid in (False,True):
            (long if b==3 else short)(b,pairs,resources,mid)
    print("PASS")
