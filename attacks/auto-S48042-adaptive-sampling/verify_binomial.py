"""Integer checks for the binomial matrices. Python 3.10+, standard library."""
from math import comb, isqrt
from fractions import Fraction as Q


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


P = 1 << 256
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


TLO = (1-RHI)/(1+RHI)
THI = Q(P-A,P+A)


def constants():
    k = upper(1+THI)
    d = isqrt(isqrt(P**4//2))
    check(2*d**4<P**4<2*(d+1)**4, "fourth root")
    lo,hi = Q(d,P), Q(d+1,P)
    b0,b1 = (1-hi)/2,(1-lo)/2
    a,r = Q(".125251875"),Q(".44113545")
    s,u = Q(".810645342"),Q("1.718289683626")
    check(b1<a<Q(1,2), "radius")
    check((1+r)*lg(s)+(1-r)*lg(u)>0, "tilts")
    # sqrt(1-t^2) = 2v/(1+v^2), v = 2^(-1/4).
    def X(z,v):
        return (1+v*v+2*v*z)/(1-v*v)
    xl,xh = X(s,lo),X(s,hi)
    yl,yh = X(u,lo),X(u,hi)
    zl,zh = X(1,lo),X(1,hi)
    y = Q(".0338324100563")
    check(lg(y)>-(1+r)*lg(xl), "fractional power")
    check(1/(1+yl)<a and y/(1+y)<a, "binomial centers")
    e1 = k-2*(a*lg(a/b1)+(1-a)*lg((1-a)/(1-b0)))
    e2 = ((1+r)*k+(1-r)*upper(1+1/yl)+upper(1+y)
          -2*lg(1+1/zh)
          +a*((1+r)*upper(xh/zl)+(1-r)*upper(yh/zl)))
    check(e1<Q(".19293387039") and e2<Q(".19293387109"), "exponents")
    print("Certified upper endpoints",float(e1),float(e2))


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
    # Approximate t^i by two integers divided by P. Use the upper
    # endpoint on the diagonal and lower endpoint on the trace.
    check(0<2*m<n and lower>1,"dimensions")
    counts = [comb(n,i) for i in range(m+1)]
    L = [int(P*TLO**i) for i in range(m+1)]
    U = [int(P*THI**i)+1 for i in range(m+1)]
    D = (P*P)
    total = diag = 0
    for j in range(m+1):
        a = [comb(m-i,j) for i in range(m+1)]
        low = [x*z for x,z in zip(L,a)]
        high = [x*z for x,z in zip(U,a)]
        bl = sum(w*x*x for w,x in zip(counts,low))
        bh = sum(w*x*x for w,x in zip(counts,high))
        # For the active threshold it is the full trace-dual
        # bound before subtracting the diagonal that is monotone.
        f = max(0,witness(low,counts,lower-1)+bl-bh)
        total += int(D*(1-THI**2)**j)*f
        diag += (int(D*(1-TLO**2)**j)+1)*bh
    check(3*total>diag,("finite lower bound",n,lower))


def tiny():
    # Exact checks at t = 3-2 sqrt(2) in the quadratic field.
    def mul(a,b):
        x,y = a
        u,v = b
        return (x*u+2*y*v,x*v+y*u)
    def scale(z,c):
        return (z[0]*c,z[1]*c)
    def add(a,b):
        return (a[0]+b[0],a[1]+b[1])
    t = (3,-2)
    h = (-16,12)
    def powers(a,n):
        x = [(1,0)]
        for _ in range(n):
            x.append(mul(x[-1],a))
        return x
    T,H = powers(t,50),powers(h,25)
    count = 0
    for n in range(1,25):
        for m in range((n+1)//2):
            # Sum over j first, then enumerate the weights on the
            # differing and common coordinates of each pair.
            pairs = {}
            for a in range(m+1):
                for b in range(m+1):
                    v = (0,0)
                    for j in range(m-max(a,b)+1):
                        v = add(v,scale(H[j],comb(m-a,j)*comb(m-b,j)))
                    pairs[a,b] = mul(T[a+b],v)
            K = []
            for d in range(n+1):
                val = (0,0)
                for i in range(d+1):
                    for q in range(n-d+1):
                        val = add(val,scale(pairs.get((i+q,d-i+q),(0,0)),
                                            comb(d,i)*comb(n-d,q)))
                K.append(val)
            for d in range(n):
                D = (comb(d,d//2)*comb(n-d-1,m-d//2)
                     if d%2==0 and d<=2*m else 0)
                check(mul(t,K[d])==add(K[d+1],scale(T[2*m+1],D)), "recurrence")
                count += 1
    print("Exact recurrences checked",count)


ROWS = [
    (16,6,18),
    (20,4,37),
    (24,5,74),
    (28,5,150),
    (30,5,213),
    (32,5,302),
    (35,6,509),
    (40,7,1194),
    (45,7,2763),
    (50,8,6343),
    (60,9,33129),
    (80,12,854387),
    (100,14,21271557),
    (128,18,1851401656),
    (150,20,61073253270),
    (200,27,169524338015204),
    (256,34,1206883679241024868)
]


if __name__=="__main__":
    constants()
    tiny()
    print("n, m, lower bound at Euclidean error 1/2")
    for n,m,lower in ROWS:
        verify_case(n,m,lower)
        print(n,m,lower)
    print("PASS")
