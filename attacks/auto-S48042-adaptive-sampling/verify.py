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


def uniform_prefix(n, R, columns):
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


PICK = 1 << 48


def combine(n,R,columns):
    d = max(columns).bit_length()
    check(len(columns)==n and all(c>=0 for c in columns)
          and 0<R<=1<<d, "matrix format")
    # Walsh inversion of the frequency table gives n-2|x_j|.
    count = [0]*(1<<d)
    for c in columns:
        count[c] += 1
    raw = walsh(count)
    # Upper bounds on averages of the Gram kernel on the binary shells.
    power = [RHI**w for w in range(n+1)]
    full = Q(1)
    norm = None
    picks = {}
    for j in range(d+1):
        m = 1<<j
        if j<d:
            hist = [0]*(n+1)
            for i in range(m,2*m):
                hist[(n-raw[i])//2] += 1
            W = sum(f*v for f,v in zip(hist,power))/m
        if R & m:
            if norm is None:
                norm = full
            else:
                # Choose a dyadic convex combination rounding the minimum.
                check(full+norm>2*W, "convex")
                z = round(PICK*(norm-W)/(full+norm-2*W))
                check(0<=z<=PICK, "probability")
                picks[j] = z
                p = Q(z,PICK)
                norm = p*p*full+2*p*(1-p)*W+(1-p)**2*norm
        if j<d:
            full = (full+W)/2
    return norm,picks


def prefix(n, R, columns):
    norm,picks = combine(n,R,columns)
    check(4*FLO**n>3*norm, "exact finite certificate")
    return float(norm/FLO**n-1)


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


# Earlier uniform lists for S48046.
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


# Weighted lists for S48053 and S48056.
WEIGHTED = {
    16: (20, (
        1,2,4,7,30,9,22,19,24,27,
        5,12,15,21,10,29,
    )),
    20: (42, (
        2,15,4,21,55,3,45,49,29,27,
        38,9,33,43,39,19,5,63,30,57,
    )),
    24: (87, (
        1,109,3,91,111,74,9,127,34,125,
        83,28,66,5,49,42,89,23,107,14,
        84,70,117,103,
    )),
    28: (175, (
        221,10,178,1,187,85,218,33,191,117,
        207,75,183,49,201,152,243,233,23,34,
        44,174,170,133,198,212,135,214,
    )),
    30: (239, (
        44,245,228,81,441,196,264,101,486,103,
        3,107,74,333,362,412,41,127,408,221,
        215,118,194,179,114,481,318,495,219,30,
    )),
    32: (349, (
        211,203,109,386,439,50,182,122,358,411,
        271,369,127,157,414,197,291,289,489,387,
        435,10,398,167,263,367,427,471,121,315,
        501,479,
    )),
    35: (576, (
        137,858,734,507,889,179,332,15,284,83,
        7,446,5,468,859,491,615,363,297,644,
        118,665,189,166,415,837,122,974,138,387,
        303,772,791,258,292,
    )),
    40: (1363, (
        1,2029,2,5,13,1625,1418,951,1493,387,
        1603,1441,607,1246,1769,875,1844,1613,572,1506,
        626,1619,122,277,998,335,791,1094,1578,827,
        892,249,1947,807,814,2038,721,1725,179,1198,
    )),
    45: (3094, (
        2089,147,3620,1402,3807,1377,3556,1054,3810,454,
        1670,2419,3919,1081,3935,710,2262,2265,2030,135,
        2005,2245,3012,471,954,3835,2241,2849,157,3189,
        2748,169,1051,753,3602,3827,3218,4013,1451,2481,
        2292,274,2095,3178,145,
    )),
    50: (7099, (
        2473,3283,698,2657,2740,5305,1190,1966,867,2584,
        5035,5893,1450,5639,3270,5430,2373,8029,1933,4076,
        6211,2830,6098,7856,3377,3144,1973,7719,1953,5777,
        4151,858,3661,50,7100,3737,1857,4627,5855,4121,
        7141,5243,6910,4204,2927,1351,3303,7876,3643,6015,
    )),
    60: (36844, (
        28141,2778,36505,33650,12117,65255,22422,2197,38780,53870,
        50323,49723,31865,19125,23923,46805,4981,34885,1954,41064,
        19882,20985,12393,25725,19217,33071,14666,29265,15094,56654,
        65118,48732,25876,24164,22181,7869,49941,48884,55497,3479,
        5150,60307,42563,33967,56790,55425,51127,21899,26708,28199,
        39311,13626,42582,37286,45528,23501,34514,45503,13435,35935,
    )),
    80: (922436, (
        545972,163283,393505,1026078,954843,689514,652601,52094,589475,871134,
        227777,189316,907055,70317,125742,679544,507266,541605,1019118,712174,
        327376,835251,130371,449014,766147,654786,214251,559672,806583,78903,
        154055,923135,1037850,380239,626343,269222,229554,782209,792778,149213,
        737835,218109,154257,751764,859875,1036828,229902,250507,699545,215201,
        956022,919119,903132,694751,8315,716685,25445,584557,607528,974742,
        320029,183749,94705,419349,16907,770473,680713,195399,443105,888969,
        945740,1022139,987385,65034,196725,124295,331837,391082,807381,383506,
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
    for n,(R,columns) in CODES.items():
        uniform_prefix(n,R,columns)
    print('Uniform lists checked',len(CODES))
    constants()
    print("n, two-letter lower, independent, adaptive, explicit prefix, E")
    for n, lower, baseline, upper in ROWS:
        check(standard(n)==baseline and general(n)==upper, "sampling table")
        check(restricted(n)==lower, "matrix lower bound")
        if n in WEIGHTED:
            R, columns = WEIGHTED[n]
            e = prefix(n,R,columns)
            check(lower<=R<upper, "explicit interval")
            print(n,lower,baseline,upper,R,e)
        else:
            print(n,lower,baseline,upper)
    print("PASS")
