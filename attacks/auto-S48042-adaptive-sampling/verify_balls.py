"""Integer checks for the Hamming ball construction. Python 3.10+, standard library."""
from math import comb, isqrt
from fractions import Fraction as Q


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


P = 1 << 128
A = isqrt(P*P//2)
check(2*A*A<P*P<2*(A+1)**2, "rho")
RHI = Q(A+1,P)


def lg(x):
    # floor throughout, hence a lower bound for log2(x)
    check(x>0, "log input")
    e = x.numerator.bit_length()-x.denominator.bit_length()
    if x<Q(2)**e:
        e-=1
    z = int(x * P / Q(2)**e)
    for _ in range(58):
        z = z*z//P
        e *= 2
        if z>=2*P:
            z//=2
            e+=1
    return Q(e,1<<58)


def upper(x):
    return -lg(1/x)


def constants():
    k = 1-lg(1+Q(A,P))
    d = isqrt(isqrt(P**4//2))
    check(2*d**4<P**4<2*(d+1)**4, "v")
    lo,hi = Q(d,P), Q(d+1,P)
    b0,b1 = (1-hi)/2,(1-lo)/2
    u,r = Q(".12504"),Q(".43583")
    s,t = Q(".98359"),Q("1.043009646")
    check(b1<u<Q(1,2), "radius")
    check(hi*t<1 and (1+r)*lg(s)+(1-r)*lg(t)>0, "tilts")

    def c(x):
        return (1+x)/(1-x)
    y = Q(".033866291")
    check(lg(y)>-(1+r)*lg(c(lo*s)), "fractional power")
    e1 = k-2*(u*lg(u/b1)+(1-u)*lg((1-u)/(1-b0)))
    e2 = ((1+r)*k+(1-r)*upper(1+1/c(lo*t))+upper(1+y)
          -2*lg(1+1/c(hi))
          +u*((1+r)*upper(c(hi*s))+(1-r)*upper(c(hi*t))-2*lg(c(lo))))
    check(e1<Q(".193242") and e2<Q(".19324523"), "exponents")
    print("Exponents, certified upper endpoints",float(e1),float(e2))


def flow(m,L):
    # Coefficients through index m, multiplied by (1+z)/(1-z) at each step.
    f = [1]*(m+1)
    for j in range(L+1):
        yield list(reversed(f))
        total = 0
        for i in range(m+1):
            e = f[i]
            f[i] += 2*total
            total += e


def witness(row,counts,R):
    # Return a lower bound on the unscaled sum of squared
    # off-diagonal entries, using the threshold in the proof.
    S = sum(p*w for p,w in zip(row,counts))
    B = sum(p*p*w for p,w in zip(row,counts))
    for p,w in sorted(zip(row,counts),reverse=True):
        if p*R<=S:
            break
        S-=p*w
        B-=p*p*w
        R-=w
        check(R>0,"remaining rank")
    return max(0,S*S//R-B)


def verify_case(n,m,lower):
    L = 18*m+70
    check(0<2*m<n,"radius")
    TLO = (1-RHI)/(1+RHI)
    h = sum(comb(2*i,i)*comb(n-1-2*i,m-i)*TLO**(-2*i)
            for i in range(m+1))/(1-RHI)
    counts = [comb(n,i) for i in range(m+1)]
    D = P**5
    weight = D
    total = 0
    for row in flow(m,L):
        check(min(row)>0,"positivity")
        total += weight*witness(row,counts,lower-1)
        weight = weight*A//P
    check(3*total>D*h,"finite lower bound")


def tiny():
    # Check the recurrence coefficient by coefficient in rho.
    # C_j(d+1) + C_{j-1}(d) + C_{j-1}(d+1) - C_j(d) = 0
    # for j>0, and C_0(d)-C_0(d+1) = D_d.
    count = 0
    for n in range(1,19):
        for m in range((n+1)//2):
            prev = [0]*(n+1)
            for j,a in enumerate(flow(m,2*n)):
                row = a+[0]*(n-m)
                def conv(d):
                    return sum(comb(d,r)*comb(n-d,t)*row[r+t]*row[d-r+t]
                               for r in range(d+1) for t in range(n-d+1))
                now = [conv(d) for d in range(n+1)]
                check(now[2*m+1]==0,"support")
                for d in range(n):
                    D = (comb(d,d//2)*comb(n-d-1,m-d//2)
                         if j==0 and d%2==0 and d<=2*m else 0)
                    check(now[d]-now[d+1]-prev[d+1]-prev[d]==D,"recurrence")
                    count+=1
                prev = now
    print("Recurrences checked",count)


ROWS = [
    (16,6,18),
    (20,7,36),
    (24,5,73),
    (28,5,148),
    (30,5,210),
    (32,6,299),
    (35,6,506),
    (40,7,1191),
    (45,7,2749),
    (50,8,6296),
    (60,9,32978),
    (80,12,851546),
    (100,14,21240910),
    (128,18,1849877334),
    (150,21,61035123111)
]


if __name__=="__main__":
    constants()
    tiny()
    print("n, m, lower bound at Euclidean error 1/2")
    for n,m,lower in ROWS:
        verify_case(n,m,lower)
        print(n,m,lower)
    print("PASS")
