"""Dense quotients in FIVE.md. Only integer and rational arithmetic."""
from fractions import Fraction as Q


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


def small():
    a=Q(141421356237,10**11)
    check(a*a<2, "lower bound on sqrt(2)")
    f=(2+a)/4
    check(2**9*f**17>32 and 2*f*f>1, "trivial support from k=9")
    for k in (7,8):
        for m in range((k+1)//2,2*k):
            minimum=2**k*f**m
            if minimum>=32:
                continue
            if (k,m)==(7,9):
                # The 31 weights sum to 144. At least four exceed four.
                check(31*4+3*5<16*9 and minimum>30, "exception")
                check(all(2*d<w for w in range(5,10)
                          for d in range(3) if 7*w>=9*(1+d)), "long weights")
                check(all(2*d<=w for w in range(1,5)
                          for d in range(3) if 7*w>=9*(1+d)), "short weights")
            else:
                q=max(Q(4**d,2**w) for d in range(k-4) for w in range(1,m+1)
                      if k*w>=m*(1+d))
                check(1+31*q<minimum, ("small",k,m))
    return f


def dense(lo, hi, f, limit):
    # Denominator 2^45 accommodates five increments of at most nine each.
    unit=1<<45
    def visit(j,n,high,total,power):
        best=long=0
        if j<=5:
            # All later masks have effective weight at least 10 if an
            # increment of size at least 10 occurs here.
            long=total+((32-(1<<(j-1)))*unit>>10)
            for u in range(10):
                if n+u<lo*j or (j==5 and n+u<10+7*(lo-2)):
                    continue
                s=max(high,u)
                add=min((unit<<(j-1))>>s,power>>u)
                a,b=visit(j+1,n+u,s,total+add,power+(power>>u))
                best=max(best,a)
                long=max(long,b)
        return max(best,total),long

    score,other=visit(1,0,0,0,unit)
    bound=1+Q(max(score,other),unit)
    check(bound<limit,"rounded score")
    # The minimum of 2^k F^m is bounded below at k=7, m/k=hi.
    den=hi.denominator
    check(2**den*f**hi.numerator>1,"positive logarithm")
    check(limit**den < 2**(7*den)*f**(7*hi.numerator),"density comparison")
    print(lo,hi,"second moment below",limit)


if __name__=="__main__":
    f=small()
    dense(Q(2),Q(3),f,Q("4.14"))
    dense(Q(3),Q(15,4),f,Q("1.92"))
    dense(Q(15,4),Q(4),f,Q("1.48"))
    print("PASS")
