"""Finite certificates for approximate rank at Euclidean error 1/2.

Python 3.10+.  No dependencies.  The witness rows use the first R indices
in a binary vector space and a binary matrix specified by its columns.
"""
from math import comb, isqrt
from fractions import Fraction as Q


def check(ok, label):
    if not ok:
        raise ArithmeticError(label)


P = 1 << 128
A = isqrt(P*P//2)
check(A*A*2 < P*P < (A+1)**2*2, "rho")
RLO, RHI = Q(A,P), Q(A+1,P)
FLO, FHI = (1+RLO)/2, (1+RHI)/2
TLO, THI = (1-RHI)/(1+RHI), (1-RLO)/(1+RLO)


def ceiling(x):
    return -(-x.numerator//x.denominator)


def savings(n, L):
    # Use a lower bound for each coefficient d_s.  The minimum over m
    # occurs at a rounded continuous minimizer or at the left endpoint.
    V, S = 0, Q(0)
    for s in range(1,n+1):
        V += comb(n,s)
        k = max(3, isqrt(4*V*(V+1))//L)
        U = min([Q(V)]+[Q(V*(V+1),m*L)+Q((m-3)*L,4) for m in (k,k+1)])
        d = TLO**s*(1-THI if s<n else 1)
        S += Q(int(d*P*P),P*P)*(V-U)
    return S


def standard(n):
    ref = ceiling(3*(FLO**(-n)-1))
    check(ref == ceiling(3*(FHI**(-n)-1)), "same ceiling")
    return ref


def general(n):
    L = 1 << (standard(n)-1).bit_length()
    check(1 < L <= 2**n, "code size")
    p = savings(n,L)/(L-1)
    R = ceiling(3*(FLO**(-n)-1+p)/(1+3*p))
    check(1<=R<=L and 3*(FLO**(-n)-1-(R-1)*p)<=R, "sample bound")
    return R


def restricted(n):
    # A trial c in (8) can be chosen by any rule. The sum is rounded down.
    d = isqrt(isqrt(P**4//2))
    check(2*d**4 < P**4 < 2*(d+1)**4, "fourth root")
    lo,hi = (1-Q(d+1,P))/2, (1-Q(d,P))/2
    weights = [comb(n,j) for j in range(n+1)]
    coeff = [Q(int(P**2*lo**j*(1-hi)**(n-j)),P**2) for j in range(n+1)]
    h = min(n, round(.03081646*n))
    trials = []
    for j in range(max(0,h-2),min(h+3,n+1)):
        q = sum(coeff[i]*weights[i] for i in range(j,n+1))
        u = sum(coeff[i]**2*weights[i] for i in range(j,n+1))
        c = (FHI**n/3+u)/q
        c = Q(int(c*P*P)+1,P*P)
        excess = sum(a*max(Q(0),v-c)**2 for a,v in zip(weights,coeff))
        trials.append(ceiling((2*c-4*FHI**n/3+excess)/c**2))
    return max(trials)


def walsh(data):
    a = list(data)
    k = 1
    while k<len(a):
        for start in range(0,len(a),2*k):
            for i in range(start,start+k):
                a[i],a[i+k] = a[i]+a[i+k],a[i]-a[i+k]
        k *= 2
    return a


def prefix(n, R, columns):
    # Exact autocorrelations, indexed by the difference of the two labels.
    N = 1 << max(columns).bit_length()
    check(len(columns)==n and 0<R<=N, "matrix format")
    h = walsh([1]*R+[0]*(N-R))
    pairs = walsh([v*v for v in h])
    check(min(pairs)>=0 and all(p%N==0 for p in pairs), "integer counts")
    check(sum(pairs)==N*R*R and pairs[0]==N*R, "pair total")
    W = [0]*(n+1)
    for i,count in enumerate(pairs):
        W[sum((c&i).bit_count()&1 for c in columns)] += count//N
    norm = sum(a*RHI**w for w,a in enumerate(W))
    # Capture of the unweighted sum is R^2 F^n / norm.
    check(4*R*R*FLO**n>3*norm, "exact finite certificate")
    return float(norm/(R*R*FLO**n)-1)


def tiny():
    # All potential pivots, kernels and balls for up to four bits.
    seen = 0
    for n in range(1,5):
        universe = frozenset(range(1,1<<n))
        spaces = {universe}
        masks = [frozenset(x for x in universe if (x&g).bit_count()%2==0)
                 for g in range(1<<n)]
        for _ in range(n):
            spaces.update({S&M for S in spaces for M in masks})
        for S in spaces:
            if not S:
                continue
            for w in S:
                if w.bit_count()!=min(x.bit_count() for x in S):
                    continue
                for s in range(1,n+1):
                    ball = {x for x in S if x.bit_count()<=s}
                    y = [len(ball&M) for M in masks if w not in M]
                    t = len(ball)
                    check(2*sum(y)==len(y)*max(t-1,0), "first moment")
                    check(4*sum(i*(i+1) for i in y)<=len(y)*t*(t+1), "second moment")
                    seen += 1
    print("Rows checked",seen)


CODES = {
    16: (20, (
        1,2,19,30,14,22,8,31,28,25,
        7,11,4,26,13,21,
    )),
    20: (42, (
        34,58,27,35,55,61,39,28,1,6,
        5,47,19,17,11,9,31,45,57,53,
    )),
    24: (87, (
        43,18,4,1,69,51,84,99,14,95,
        102,29,63,105,74,13,76,58,23,119,
        2,53,124,27,
    )),
    28: (176, (
        1,2,156,202,232,26,199,8,246,215,
        103,81,12,171,153,159,69,46,61,123,
        51,180,57,21,11,237,186,117,
    )),
    30: (243, (
        170,276,4,451,172,136,310,359,181,452,
        33,489,478,413,1,503,147,207,90,155,
        377,150,476,22,248,303,380,251,300,28,
    )),
    32: (351, (
        267,2,102,233,490,449,69,247,158,132,
        309,302,268,36,389,117,93,150,418,315,
        359,84,269,408,333,74,394,198,157,218,
        305,184,
    )),
    35: (587, (
        169,63,685,443,61,825,342,638,76,153,
        337,292,1017,433,958,947,367,528,38,261,
        94,409,178,974,835,415,93,307,970,500,
        865,362,28,821,549,
    )),
    40: (1373, (
        551,2,1952,1626,1371,1635,846,81,1667,47,
        338,1981,951,744,1679,691,1877,1064,1478,1309,
        970,1452,1238,419,320,929,825,976,1111,898,
        1942,1904,267,1858,782,1577,231,1022,1812,752,
    )),
    45: (3116, (
        2200,412,2080,1782,415,2322,2293,1773,1311,236,
        3239,18,3855,307,192,692,3957,1829,3091,211,
        2462,610,482,248,1563,2697,1605,3699,2341,1583,
        2157,1416,2088,3004,2968,2433,1224,341,3949,2771,
        3389,3510,2481,2721,3568,
    )),
    50: (7106, (
        5677,1846,1157,724,1746,3157,1336,5576,4260,648,
        7626,6374,5407,2259,1849,6150,4622,6851,5617,6129,
        2891,4787,7397,3793,4919,859,5589,2731,5595,3240,
        2372,4225,909,53,8069,1930,4591,2478,3267,2411,
        8164,2137,4041,2336,4854,4413,1797,3739,962,6334,
    )),
}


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
    d = isqrt(isqrt(P**4//2))
    lo,hi = (1-Q(d+1,P))/2, (1-Q(d,P))/2
    t0 = binary((1-hi)/FHI)[0]/binary((1-lo)/lo)[1]
    t1 = binary((1-lo)/FLO)[1]/binary((1-hi)/hi)[0]
    l,h=Q(30816460626,10**12),Q(30816460627,10**12)
    check(hi**2/FLO<l<t0<t1<h<lo, "tail split")
    for (a,b),k in [(rate,134307035),(beta,270472655),
                    ((H(l,0),H(h,1)),198469986)]:
        check(Q(k,10**9)<a<b<Q(k+1,10**9), "exponent")
        print("Constant between",k,"and",k+1,"in units of 10^(-9)")


# Each row gives n, the lower bound restricted to the two letters,
# the independent reference count and the thinned adaptive upper bound.
ROWS = [
    (16,17,35,31),
    (20,34,69,61),
    (24,69,132,120),
    (28,135,250,225),
    (30,192,344,318),
    (32,274,474,436),
    (35,465,763,719),
    (40,1114,1688,1615),
    (45,2613,3728,3609),
    (50,6004,8231,8086),
    (60,31005,40110,39713),
    (80,823844,952061,949027),
    (100,20667700,22597064,22582172),
    (128,1817092977,1903674526,1903453989),
    (150,60288049817,62017960262,62016306984),
]


if __name__ == "__main__":
    tiny()
    constants()
    print("n, two-letter lower, independent, adaptive, explicit prefix, E")
    for n, lower, baseline, upper in ROWS:
        check(standard(n)==baseline and general(n)==upper, "sampling table")
        check(restricted(n)==lower, "matrix lower bound")
        if n in CODES:
            R, columns = CODES[n]
            e = prefix(n,R,columns)
            check(lower<=R<upper, "explicit interval")
            print(n,lower,baseline,upper,R,e)
        else:
            print(n,lower,baseline,upper)
    print("PASS")
