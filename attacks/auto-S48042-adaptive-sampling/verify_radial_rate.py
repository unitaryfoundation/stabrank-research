"""Certificate for the asymptotic comparison in RADIAL.md.

All logarithms in this file are natural after multiplication by ln(2).
"""
from fractions import Fraction as Q
from math import isqrt

S = 1 << 224
P = 1 << 148
A = [Q(x) for x in (
    "0.192", "0.001041", "0.00001116", "1.767e-7", "3.3e-9",
    "6.75e-11", "1.47e-12", "3.33e-14", "7.78e-16", "1.86e-17",
    "4.58e-19", "1.14e-20", "2.88e-22", "7.35e-24", "1.89e-25")]


def check(ok,reason):
    if not ok:
        raise ArithmeticError(reason)


def binary_lo(v):
    """Round down after each binary digit."""
    e=v.numerator.bit_length()-v.denominator.bit_length()
    if v<Q(2)**e:
        e-=1
    x=int(v*S/Q(2)**e)
    check(S<=x<2*S, "normalization")
    for j in range(148):
        x=x*x//S
        e*=2
        if x>=2*S:
            e+=1
            x//=2
    return Q(e,P)


def sqrt_lo(v):
    x=Q(isqrt(int(v*P*P)),P)
    check(x*x<=v<(x+Q(1,P))**2,"square root")
    return x


def run():
    # ln 2 = 2 atanh(1/3). Bound the tail by a geometric progression.
    L=2*sum(Q(1,j*3**j) for j in range(1,151,2))
    H=L+Q(3,151*3**151)
    def lo(v):
        w=binary_lo(Q(v))
        return min(w*L,w*H)
    def hi(v):
        return -lo(1/Q(v))

    root=sqrt_lo(Q(2))
    x,y=3-2*(root+Q(1,P)),3-2*root
    u,v=Q(37017583652,10**12),Q(37017583653,10**12)
    check(-u*lo(u)-(1-u)*lo(1-u)<lo(1+x), "lower endpoint")
    check(-v*hi(v)-(1-v)*hi(1-v)>hi(1+y), "upper endpoint")
    G,R=(1-v)/v,(1-u)/u
    check(G*x>1,"geometric tails")
    beta=hi(2/(1+x))+u*hi(y)
    cap=lo(2/(1+y))
    check(lo(2/(1+y))+v*lo(x)>Q(46954,100000) and
          beta<Q(46955,100000) and cap>Q(53479,100000),"budgets")
    # A common bound for any two shell draws, evaluated at 1/8.
    gap=2*lo(1+x)+v*lo(x)-6*v*H-hi(1+y/4+Q(1,64))
    check(gap>Q(39,1000),"small sums")
    first=second=1/G
    gain=Q(0)
    for i,a in enumerate(A):
        q=Q(178,1000) if i==0 else a
        r=q*q/(1+q*q)
        D=a*hi(a/r)+(1-a)*hi((1-a)/(1-r))
        B=D+2*q/(1+q*q)
        C=a*(1+hi(2/a))
        check(0<a<Q(1,2) and min(B,C)>0,"parameters")
        volume=(1-1/R)*R**i
        first+=volume*B
        second+=volume*C
        gain+=(G*x)**i*sqrt_lo(4*a*(1-a))
    value=1/(R*y)+(1-1/(G*x))*gain
    print("Budgets",float(beta),float(cap))
    print("Costs below",float(first*beta),float(second*beta))
    print("Relative gain above",float(value))
    check(first*beta<Q(4687,10000) and second*beta<Q(5232,10000),
          "two strict margins")
    check(value>Q(13235,10000),"gain")


if __name__=="__main__":
    run()
    print("PASS")
