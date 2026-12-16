"""Rational checks for the weighted final parity check in BASIS.md."""
from math import comb, isqrt
from fractions import Fraction as Q
from functools import lru_cache

def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


P = 1 << 224
A = isqrt(P*P//2)
check(A*A*2 < P*P < (A+1)**2*2, "rho")
RLO, RHI = Q(A,P), Q(A+1,P)
FLO, FHI = (1+RLO)/2, (1+RHI)/2
TLO, THI = (1-RHI)/(1+RHI), (1-RLO)/(1+RLO)


def ceiling(x):
    return -(-x.numerator//x.denominator)



def down(x):
    return Q(x.numerator*P//x.denominator,P)


def up(x):
    return -down(-x)


def pow_interval(x,y,n):
    return down(x**n),up(y**n)


def mul_interval(x,y,s,t):
    vals=(x*s,x*t,y*s,y*t)
    return min(vals),max(vals)


@lru_cache(maxsize=2048)
def hyper(x):
    """Enclose cosh(x)-1 and sinh(x)-x by dyadic intervals."""
    if x==0:
        return (Q(0),Q(0)),(Q(0),Q(0))
    z=abs(x)
    r=0
    while z>1:
        z/=2
        r+=1
    # First 60 degrees of exp(z), with the next term doubled as tail.
    a=b=P
    lo=hi=P
    for j in range(1,62):
        d=z.denominator*j
        a=a*z.numerator//d
        b=(b*z.numerator+d-1)//d
        if j<=60:
            lo+=a
            hi+=b
        else:
            hi+=2*b
    for _ in range(r):
        lo=lo*lo//P
        hi=(hi*hi+P-1)//P
    # Invert the interval to recover exp(-abs(x)).
    c,d=P**2//hi,(P**2+lo-1)//lo
    C=Q(lo+c,2*P)-1,Q(hi+d,2*P)-1
    S=Q(lo-d,2*P)-abs(x),Q(hi-c,2*P)-abs(x)
    return C,S if x>0 else (-S[1],-S[0])


def average(x,y):
    if not y:
        return hyper(x)[0]
    a,b=hyper(x+y)[1]
    c,d=hyper(x)[1]
    return (down((a-d)/y),up((b-c)/y)) if y>0 else (down((b-c)/y),up((a-d)/y))


def kraw(n,d,s):
    return [sum((-1)**k*comb(d,k)*comb(n-d,j-k) for k in range(j+1))
            for j in range(1,s+1)]


def saving(n,r,s,f):
    p=Q(2,1<<r)
    check(0<r<=n and 0<s<=n and 0<=f<=100000,"profile")
    alpha=[Q(1)]*(s-1)+[Q(f,100000)]
    weights=[pow_interval(TLO,THI,j) for j in range(1,s+1)]
    main=sum(comb(n,j)*w*h for j,(w,(h,_)) in enumerate(zip(alpha,weights),1))
    cost=0
    for d in range(n+1):
        x=Q(0)
        extra=0
        for k,a,(w,v) in zip(kraw(n,d,s),alpha,weights):
            y=p*a*k
            z,t=average(x,y)
            lo,hi=mul_interval(z,t,w,v)
            extra+=a*k*(hi if k>=0 else lo)
            x+=y
        w,v=pow_interval(1+TLO,1+THI,n-d)
        h,g=pow_interval(1-THI,1-TLO,d)
        # Walsh transform of the nonzero-word weights.
        h0,h1=w*h-1,v*g-1
        u=mul_interval(h0,h1,*hyper(x)[0])[1]
        cost+=comb(n,d)*(u+extra)
    return down(main-cost/(p*2**n))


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

    def H(x,i):
        return x*binary(1/x)[i]+(1-x)*binary(1/(1-x))[i]

    kl,kh=binary(1/FHI)[0],binary(1/FLO)[1]
    al,ah=binary(1/THI)[0],binary(1/TLO)[1]
    u,v=Q(37017583652,10**12),Q(37017583653,10**12)
    check(H(u,1)<kl<kh<H(v,0), "entropy root")
    rate=(kl-ah*v,kh-al*u)
    beta=(al/(2*binary((1-u)/u)[1]),ah/(2*binary((1-v)/v)[0]))
    gap=2*kl-ah*v-6*v-binary(1+THI/4+Q(1,64))[1]
    check(gap>Q(58,1000),"two-word gap")
    for (a,b),k in [(rate,134307035),((1-3*beta[1],1-3*beta[0]),188582033),
                    ((1-2*beta[1],1-2*beta[0]),459054689)]:
        check(Q(k,10**9)<a<b<Q(k+1,10**9),"exponent enclosure")
        print("Constant in units of 1e-9",k,k+1)


CASES = [
    (40, [(11,3,52810)]),
    (45, [(12,3,100000)]),
    (50, [(14,4,21407)]),
    (60, [(15,4,38729),(13,3,100000)]),
    (80, [(20,5,61405)]),
    (100, [(25,6,53343)]),
    (128, [(31,7,58116)]),
    (150, [(36,8,37688)]),
    (180, [(43,9,74408)]),
    (200, [(47,10,22716),(45,10,1559)]),
    (256, [(60,12,47600),(56,11,63638)]),
]


def finite(n,parts):
    Z=up(FLO**(-n)-1)
    total=0
    needed=Q(3)
    for j,(r,s,f) in enumerate(parts):
        L=1<<r
        S=saving(n,r,s,f)
        check(0<S<Z,"saving")
        step=S/(L-1)
        R=L if j+1<len(parts) else ceiling(needed*(Z+step)/(1+needed*step))
        check(0<R<=L,"size")
        needed-=R/(Z-step*(R-1))
        total+=R
    check(needed<=0,"error criterion")
    return total


COUNTS = [1597,3546,8023,39328,943908,22541515,1902600024,
          62009413352,7171120936947,170208268721827,1207992031806118107]


if __name__=="__main__":
    constants()
    for (n,parts),target in zip(CASES,COUNTS,strict=True):
        check(finite(n,parts)==target,"certified size")
        print(n,target)
    print("PASS")
