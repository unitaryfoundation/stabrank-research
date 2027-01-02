"""Exact checks for two-sided reconstruction and the exponent certificates.

Call from the repository root via scripts/run_capped.py. No dependencies.
"""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import comb


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def rm27():
    """Enumerate binary alternating forms by rank, then their affine shifts."""
    counts = {0: 1}
    for d in range(7):
        new = Counter()
        for r, n in counts.items():
            new[r] += n * (1 << r)
            new[r + 2] += n * ((1 << d) - (1 << r))
        counts = {r: n for r, n in new.items() if n}
    weights = Counter()
    for r, n in counts.items():
        bias = 1 << (7 - r // 2)
        for sign in (-1, 1):
            weights[(128 + sign*bias)//2] += n * (1 << r)
        weights[64] += 2 * n * (128 - (1 << r))
    require(sum(weights.values()) == 2**29, "RM dimension")
    require(all(w % 8 == 0 for w in weights), "8-divisibility")
    require(min(w for w in weights if w) == 32, "minimum distance")
    return weights


def enumerator(weights, q, t=8):
    # j = number of ones among the t uniformly punctured coordinates.
    return [sum(n * comb(w, j) * comb(128-w, t-j) * q**(w-j)
                for w, n in weights.items() if j <= w <= 128-t+j)
            / (2**29 * comb(128, t)) for j in range(t+1)]


def positive_unit_interval(coeff, depth=0):
    """Bernstein subdivision at 1/2. Input is in the Bernstein basis."""
    if min(coeff) > 0:
        return 1
    require(depth < 20, "failed positivity certificate")
    left, right = [], []
    while coeff:
        left.append(coeff[0])
        right.append(coeff[-1])
        coeff = [(a+b)/2 for a,b in zip(coeff, coeff[1:])]
    return (positive_unit_interval(left, depth+1)
            + positive_unit_interval(right[::-1], depth+1))


def verify_matching():
    q = Q(731072, 10**6)
    require(q**1279 * 2**578 > 1, "q upper bound")
    weights = rm27()
    require(weights == {0: 1, 32: 10668, 48: 5291328, 56: 112881664,
                        64: 300503590, 72: 112881664, 80: 5291328,
                        96: 10668, 128: 1}, "weight table")
    print("Weight counts", sorted(weights.items()))
    f = enumerator(weights, q)
    # Certify 16 F(t)/(1+t^2)^4 < B for every t >= 0.
    B = Q(3428,10**11)
    # Coefficients of B(1+t^2)^4 - 16 F(t) in the power basis.
    p = [(B*comb(4,j//2) if j%2 == 0 else 0) - 16*f[j] for j in range(9)]
    # t = z/(1-z). Multiply by (1-z)^8 and express in Bernstein form.
    leaves = positive_unit_interval([p[j]/comb(8,j) for j in range(9)])
    print("Positive Bernstein intervals", leaves)
    I = Q(20665,100000)
    c = 120*I
    require(B**c.denominator * 2**c.numerator < 1, "moment bound")


def check_encoding():
    # Equations are tested as integer exponents modulo 8. Each of the eight
    # Z faults on a single triple must produce exactly the stated sign.
    triples = list(product(range(2), repeat=3))
    for x,y,z in triples:
        p = (x,y,x^y)
        a = tuple(u^z for u in p)
        require(sum(a)%2 == z, "decode z")
        for f,g,h in triples:
            raw = sum(a) + 4*(f*a[0]+g*a[1]+h*a[2])
            after_cz = raw - 4*z*(x+y)
            shift = (f^h)*x + (g^h)*y + (f^g^h)*z
            require((after_cz - sum(p) - 3*z - 4*x*y*z - 4*shift)%8 == 0,
                    "phase with fault")
    # Direct unnormalized Fourier sum for all compressed shifts, including
    # unequal physical bit patterns with equal syndromes, and all data.
    rows = (0b111100, 0b001111)
    words = [0, rows[0], rows[1], rows[0]^rows[1]]
    require(all((d&e&f).bit_count()%2 == 0
                for d,e,f in product(words,repeat=3)), "triple condition")
    for mask,word in enumerate(words):
        phase = (12*(mask&1)+12*(mask>>1)-12*(mask&1)*(mask>>1))
        require((3*word.bit_count() - phase)%8 == 0, "Clifford correction")
    def syndrome(a):
        return sum(((a&g).bit_count()%2)<<i for i,g in enumerate(rows))
    for a in range(64):
        for s in range(4):
            acc = sum((-1)**((z&a).bit_count()+(s&v).bit_count())
                      for v,z in enumerate(words))
            require(acc == 4*(syndrome(a) == s), "Fourier filter")
    print("All single-triple fault phases and a six-pair syndrome circuit passed")


def params(name, x, u, b, I, rho, per_pair, bound):
    for a, y in [x,u,b]:
        require(0<a<1 and y>0 and a*a+y*y==1, "circle")
    x,yx = x
    u,yu = u
    b,yb = b
    lam = 2*(1-yu)/(u+yu)
    require(0 < lam < 1, "decay range")
    slack = I-rho-2*(1-x*u-yx*yu)/(u+yu)
    require(rho>0 and slack>0, "transport margin")
    c = ((1-b)*rho/2-2*(1-x*b-yx*yb))/(per_pair*(1+b))
    require(c > bound, "exponent")
    expected = {"CCZ": Q(53603867,1968844800), "T, ordinary RM": Q(587911,69448440),
                "T, matched RM": Q(7888789,925979200),
                "T, mixed RM": Q(337119181047991,39549939000000000)}
    require(c == expected[name], "exact exponent")
    print(name, "lambda", lam, "slack", slack, "c", c, float(c))
    return lam


def moment(lam, q, counts, n, I):
    require(q**lam.denominator * 2**lam.numerator > 1, "q > 2^-lambda")
    raw = sum(num*q**w for w,num in counts.items())/sum(counts.values())
    p = n*I
    require(raw**p.denominator * 2**p.numerator < 1, "moment")


def convolve(a, b):
    out = [Q(0)] * (len(a)+len(b)-1)
    for j, x in enumerate(a):
        for k, y in enumerate(b):
            out[j+k] += x*y
    return out


def verify_mixed():
    # One 8-mark block and two 9-mark blocks, one global matching.
    x = Q(1003,1885), Q(1596,1885)
    u = Q(5537,7585), Q(5184,7585)
    b = Q(11544,23425), Q(20383,23425)
    I = Q(132323,644400)
    rho = Q(79392343,500000000)
    lam = params("T, mixed RM",x,u,b,I,rho,3,Q(8523886,10**9))
    require(lam == Q(4802,10721), "mixed lambda")
    q = Q(7331061539,10**10)
    require(q**lam.denominator * 2**lam.numerator > 1, "mixed q")
    weights = rm27()
    f8, f9 = (enumerator(weights,q,t) for t in (8,9))
    f = convolve(f8,convolve(f9,f9))
    require(len(f) == 27, "degree")
    B = Q(74207674,10**30)
    h = I*358
    require(h == Q(132323,1800), "block exponent")
    require(B**h.denominator * 2**h.numerator < 1, "mixed moment")
    p = [(B*comb(13,j//2) if j%2 == 0 else 0) - 8192*f[j] for j in range(27)]
    leaves = positive_unit_interval([p[j]/comb(26,j) for j in range(27)])
    print("Mixed Bernstein intervals", leaves)


def certificate():
    verify_matching()
    check_encoding()
    x = Q(3959,6409), Q(5040,6409)
    u = Q(299,349), Q(180,349)
    b = Q(1679,2929), Q(2400,2929)
    I = Q(218,703)
    lam = params("CCZ",x,u,b,I,Q(215112,10**6),1,Q(27226,10**6))
    require(lam == Q(338,479), "CCZ lambda")
    moment(lam,Q(6131719,10**7),{0:1,1:1},1,I)
    x = Q(836,1565), Q(1323,1565)
    u = Q(663,905), Q(616,905)
    b = Q(612,1237), Q(1075,1237)
    I = Q(2057,10000)
    lam = params("T, ordinary RM",x,u,b,I,Q(15864,10**5),3,Q(8465,10**6))
    require(lam == Q(578,1279), "ordinary RM lambda")
    moment(lam,Q(731072,10**6),rm27(),128,I)
    lam = params("T, matched RM",x,u,b,Q(20665,10**5),Q(159598,10**6),3,Q(8519,10**6))
    require(lam == Q(578,1279), "matched RM lambda")
    require(Q(8519,10**6) > Q(561,162500), "comparison")


def multiply(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def dagger(x):
    return [[z.conjugate() for z in c] for c in zip(*x)]


def subtract(a,b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]


def norm2(x):
    return sum(a.real*a.real+a.imag*a.imag for row in x for a in row)


def sign(z):
    return (-1)**z.bit_count()


def test_twirl():
    # Complex Gaussian integer matrices, small enough for all arithmetic
    # in Python's double-precision complex representation to be exact.
    for k in (1,2,3):
        n = 4**k
        S = [a for a in range(n) if ((a>>k)&a).bit_count()%2 == 1]
        assert S
        a = [[complex((i+3*j)%5-2, (i*j+4)%7-3)
              for j in S] for i in range(n)]
        b = [[complex((3*i+j)%9-4, (i+j)%3-1)
              for j in S] for i in range(n)]
        # Work with the error Gram matrices to reduce the runtime.
        ga,gb = multiply(dagger(a),a), multiply(dagger(b),b)
        want = sum(ga[i][i]*gb[i][i] for i in range(len(S)))
        got = sum(sign(c&(i^j))*ga[s][t]*gb[t][s]
                  for s,i in enumerate(S) for t,j in enumerate(S)
                  for c in range(n))
        require(got == n*want, "Gram expectation")
        if k <= 2:
            total = 0
            for c in range(n):
                ac = [[z*sign(c&j) for z,j in zip(r,S)] for r in a]
                total += norm2(multiply(ac, dagger(b)))
            require(total == n*want, "Frobenius expectation")
    # The Bell sign realization must be local on the two output legs.
    for v,w,p,q,j in product(range(4),repeat=5):
        # Z^p X^q on both legs maps |j,j+v> to |j+q,j+q+v>
        out = sign(w&j)*sign(p&(j^q))*sign(p&(j^q^v))
        require(out == sign(p&v)*sign(q&w)*sign(w&(j^q)), "Bell sign")
    print("Two-sided complex Gram identity and local Bell signs passed")



def tagged():
    # Two data bits per pair. The raw position z complements the block.
    for g in (1,2):
        n=2*g+1
        masks=[0b00011,0b00101,0b01111,0b10111][:2*g]
        enc={}
        for a in range(1<<(2*g)):
            y=0
            for j,b in enumerate(masks):
                if (a>>j)&1:
                    y^=b
            require(y.bit_count()%2==0,"even subspace")
            parity=sum(((a>>(2*j))&3)==3 for j in range(g))%2
            linear=((a&1)^((a>>1)&1))
            require((y.bit_count()//2)%2 == (parity^linear), "swap phase")
            for z in range(2):
                x=y^(((1<<n)-1)*z)
                enc[x]=(a,z)
                for e in range(1<<n):
                    left=x.bit_count()+4*(x&e).bit_count()-4*linear*z
                    right=(y.bit_count()+n*z+4*z*parity+4*(y&e).bit_count()
                           +4*z*e.bit_count())
                    require((left-right)%8 == 0, "tagged fault identity")
        require(len(enc)==2**n, "invertible linear encoding")
        for p,q,t in product(range(2),repeat=3):
            z=sum(sign((s^t)&p)*sign(s&q) for s in range(2))
            require(z==2*int(p==q)*sign(t&p), "control translation")

    data=[
        (1,(78923,94764,123325),(340,189,389),(15648,24265,28873),
         Q(400,529),Q(236830737,400000000),Q(6101,18539),Q(230093637,10**9),
         Q(192,10000),Q(516195545888809,26354651160000000)),
        (2,(36059,51060,62509),(272,225,353),(124356,215683,248965),
         Q(256,497),Q(979297369,2000000000),Q(1525,7176),Q(162999681,10**9),
         Q(163,10000),Q(1138382102153310061,58339805972500000000)),
    ]
    def circle(triple):
        a,b,c=triple
        require(a*a+b*b==c*c and min(triple)>0,"circle")
        return Q(a,c),Q(b,c)
    for g,X,U,B,lam,q,I,rho,delta,exact in data:
        x,yx=circle(X)
        u,yu=circle(U)
        b,yb=circle(B)
        require(lam==2*(1-yu)/(u+yu), "lambda")
        require(max(x,b)/4 <= u and max(yx,yb)/4 <= yu, "tag inside rectangle")
        moment(g*lam,q,{0:1,1:1},1,g*I)
        tau=2+Q(1,g)
        require(I-rho>2*(1-x*u-yx*yu)/(u+yu), "swap savings")
        require(4*tau*delta>rho, "relative error exponent")
        loss=1-x*b-yx*yb
        rate=((1-b)*rho-2*loss)/(tau*(1+b))
        reduced=rate-rho*loss/(tau*(1+b))
        require(rate==exact, "tagged rate")
        require(reduced > Q(19218 if g==1 else 19329,10**6), "four sites")
        if g==1:
            require(rate>Q(195865,10**7), "small error, T")
            require(3*rate>Q(587595,10**7), "small error, CCZ")
            require(rho<4*Q(576,10**4),"CCZ accuracy")
        else:
            require(rate>Q(195129,10**7),"small error, paired T")
        print("Tag g =",g,"rate",rate,float(rate),"four sites",float(reduced))


# Each direction is (2z,1-z^2)/(1+z^2), z = numerator/denominator.
# Intervals for t start at the entry in the first column divided by 2000.
# A row ends where the next row begins. The last ends at infinity.
DIRECTIONS = [
    (0,20,69), (319,32,99), (619,41,114), (887,7,18),
    (1109,16,39), (1281,45,106), (1402,42,97), (1477,7,16),
    (1518,51,116), (1538,41,93), (1550,34,77), (1557,19,43),
    (1561,23,52), (1569,35,79), (1584,4,9), (1618,43,96),
    (1733,54,119),
]


def circle_pair(a, b):
    return Q(2*a*b,a*a+b*b), Q(b*b-a*a,b*b+a*a)


def exp_interval(y):
    # 0 <= y < 1. After degree 16 the ratio of terms is less than 1/2.
    require(0 <= y < 1, "exponential argument")
    s = v = Q(1)
    for i in range(1,17):
        v *= y/i
        s += v
    return s, s+2*v*y/17


def negpow(s):
    # Bound 2^(-s) between two rational numbers.
    lo,hi = Q(69314718055994,10**14),Q(69314718055995,10**14)
    require(exp_interval(lo)[1] < 2 < exp_interval(hi)[0], "natural log 2")
    n = int(s)
    alpha = s-n
    return (Q(1,2**n)/exp_interval(alpha*hi)[1],
            Q(1,2**n)/exp_interval(alpha*lo)[0])


def pullback(P, endpoint1, endpoint2):
    # Return (b+dz)^n P((a+cz)/(b+dz)), n = deg P.
    a,b = endpoint1
    c,d = endpoint2
    def times(v, x, y):
        return [s*x+t*y for s,t in zip(v+[0],[0]+v)]
    out, mult = [P[-1]], [1]
    for p in reversed(P[:-1]):
        mult = times(mult,b,d)
        out = [s+p*t for s,t in zip(times(out,a,c),mult)]
    return out


def certify_positive(P, depth=0):
    # Positive coefficients prove positivity for z >= 0 and at infinity.
    if min(P)>0:
        return 1
    require(depth<16, "interval did not certify")
    return (certify_positive(pullback(P,(0,1),(1,1)),depth+1)
            + certify_positive(pullback(P,(1,1),(1,0)),depth+1))


def multiple_rectangles():
    weights = rm27()
    x,yx = circle_pair(381,1333)
    b,yb = circle_pair(89,341)
    rho = Q(1597036,10**7)
    c = ((1-b)*rho/2-2*(1-x*b-yx*yb))/(3*(1+b))
    require(c>Q(8664,10**6), "fixed error with 25 marks")
    require(c == Q(4440973777247,512577468750000), "rate fraction")
    print("25 marks",c,float(c))
    edges = [(a,2000) for a,_,_ in DIRECTIONS]+[(1,0)]
    require(edges[0][0]==0, "first endpoint")
    count = 0
    for (start,m,n),L,H in zip(DIRECTIONS,edges,edges[1:]):
        require(L[0]*H[1]<H[0]*L[1], "endpoints")
        u,yu = circle_pair(m,n)
        lam = 2*(1-yu)/(u+yu)
        require(0<lam<1, "angle")
        J = 206*(rho+2*(1-x*u-yx*yu)/(u+yu))
        q = Q(int(negpow(lam)[1]*2**38)+1,2**38)
        B = Q(int(negpow(J)[0]*2**96),2**96)
        f = enumerator(weights,q,25)
        f2 = convolve(f,f)
        P = [(B*comb(25,j//2) if j%2==0 else 0) - 2**25*v
             for j,v in enumerate(f2)]
        # Remove a common denominator.
        den = (2**29 * comb(128,25) * (2**38)**103)**2
        whole = [int(p*den) for p in P]
        require(all(a==p*den for a,p in zip(whole,P)), "integer scaling")
        leaves = certify_positive(pullback(whole,L,H))
        count += leaves
    require(count==22 and len(DIRECTIONS)==17, "interval count")
    print("Positive subintervals for the 25-mark bound",count)


# A deterministic set of marks on the points of F_2^7, labelled in binary.
MARKED = (0,1,11,14,24,28,31,37,41,48,49,50,64,66,70,74,84,96,99,102,
          105,117,118,120,126)
FIXED_DIRECTIONS = [
    (0,36,125), (1567,29,90), (3025,5,14), (4284,5,13),
    (5324,15,37), (6145,47,112), (6737,3,7), (7125,36,83),
    (7350,24,55), (7463,7,16), (7523,32,73), (7562,43,98),
    (7583,18,41), (7602,29,66), (7622,51,116), (7641,11,25),
    (7663,48,109), (7685,26,59), (7710,15,34), (7756,42,95),
    (7833,55,124), (8027,43,96), (8460,41,90),
]


def fixed_profile(marked=MARKED):
    p = len(marked)
    # The constant monomial complements a word, changing (w,j) to (128-w,p-j).
    require(len(set(marked))==p and p in (23,24,25,26) and min(marked)>=0 and max(marked)<128,"marks")
    mask = sum(1<<i for i in marked)
    generators = [sum(1<<i for i in range(128) if i&z==z)
                  for z in range(1,128) if z.bit_count()<=2]
    require(len(generators)==28, "linear and quadratic monomials")

    def words(gens):
        span = [0]
        for g in gens:
            span += [v^g for v in span]
        return span

    short = words(generators[:14])
    second = words(generators[14:])
    a = [[0]*(p+1) for _ in range(129)]
    for u in second:
        for v in short:
            word = u^v
            a[word.bit_count()][(word&mask).bit_count()] += 1
    prof = {w:[a[w][j]+a[128-w][p-j] for j in range(p+1)]
            for w in range(129) if any(a[w]) or any(a[128-w])}
    require({w:sum(row) for w,row in prof.items()}==rm27(),"full weights")
    require(prof[32][:3]=={23:[0,36,335],24:[0,22,258],25:[0,12,178],26:[0,0,148]}[p], "weight 32 check")
    return prof


def fixed_marks(prof):
    x,yx = circle_pair(299,1044)
    b,yb = circle_pair(17,65)
    rho = Q(1601111,10**7)
    c = ((1-b)*rho/2-2*(1-x*b-yx*yb))/(3*(1+b))
    print("Deterministic marks",c,float(c))
    require(c>Q(866523,10**8), "deterministic mark rate")
    edges = [(a,10000) for a,_,_ in FIXED_DIRECTIONS]+[(1,0)]
    count = 0
    for (_,m,n),L,H in zip(FIXED_DIRECTIONS,edges,edges[1:]):
        require(L[0]*H[1]<H[0]*L[1], "endpoints")
        u,yu = circle_pair(m,n)
        lam = 2*(1-yu)/(u+yu)
        require(0<lam<1, "angle")
        J = 206*(rho+2*(1-x*u-yx*yu)/(u+yu))
        q = Q(int(negpow(lam)[1]*2**38)+1,2**38)
        B = Q(int(negpow(J)[0]*2**96),2**96)
        f = [sum(row[j]*q**(w-j) for w,row in prof.items() if row[j])/2**29
             for j in range(26)]
        P = [(B*comb(25,j//2) if j%2==0 else 0) - 2**25*v
             for j,v in enumerate(convolve(f,f))]
        den = (2**29 * (2**38)**103)**2
        whole = [int(p*den) for p in P]
        require(all(a==p*den for a,p in zip(whole,P)), "integer scaling")
        count += certify_positive(pullback(whole,L,H))
    require(count==32 and len(FIXED_DIRECTIONS)==23, "fixed intervals")
    require(c==Q(16104879678163,1858561403437500), "fixed rate fraction")
    print("Fixed marks positive subintervals",count)



# Section 12. Endpoint / 10000, first and second rational directions,
# and Bernoulli parameter / 1000. When p = 0 use Section 10 directly.
COVER = [
    (0,23,80,0,1,0), (1544,9,28,0,1,0), (2957,40,109,17,71,467),
    (4226,21,53,1,4,321), (5377,38,91,29,112,220), (6313,16,37,4,15,153),
    (7091,59,133,34,125,105), (7678,58,129,30,109,81),
    (8007,52,115,34,123,71), (8161,34,75,23,83,66),
    (8237,59,130,33,119,63), (8329,46,101,37,133,58),
    (8554,50,109,33,118,46),
]


def root_above(v, order):
    # A rational upper enclosure for a positive square or fourth root.
    from math import isqrt
    require(order in (2,4) and v>0, "radical")
    m = int(v*2**(48*order))
    a = isqrt(m)
    if order == 4:
        a = isqrt(a)
    r = Q(a+1,2**48)
    require((r-Q(1,2**48))**order <= v < r**order, "root enclosure")
    return r


def cover_weights(h,l,i,j,t,x,yx):
    u,yu = circle_pair(h,l)
    require(0 < h < l, "positive inner direction")
    W = 2*(u+yu)
    lam = 4*(1-yu)/W
    require(0 < lam < 1, "cover angle")
    d = 4*(1-u*x-yu*yx)/W
    A = B = Q(1)
    p = Q(t,1000)
    require(0<=p<1, "probability")
    if p:
        a,ya = circle_pair(i,j)
        require(0 < i < j, "positive transport direction")
        step = W/(8*(a+ya))
        d += 4*step*(1-x*a-yx*ya)/W
        s = root_above((u+step*a)**2+(yu+step*ya)**2,2)
        # Lower g increases the zero-block weight. Round it down
        # before the Taylor bound to keep denominators modest.
        g = 412*(1+step-s)/W
        require(g>0 and g<=103*d, "direct transport gain")
        h0 = Q(int(4*g*2**42),2**42)
        pwr = negpow(h0)[1]
        A = root_above(1/(1-p+p/pwr),4)
        B = root_above(1/(1-p),4)
    q = Q(int(negpow(lam)[1]*2**38)+1,2**38)
    return q, d, A, B


def zero_blocks(prof):
    x,yx = circle_pair(103,360)
    b,yb = circle_pair(93,356)
    rho = Q(16011,100000)
    c = ((1-b)*rho/2-2*(1-x*b-yx*yb))/(3*(1+b))
    require(c == Q(147145865215531,16959764765400000), "cover rate")
    require(c > Q(867617,10**8), "rounded cover rate")
    require(prof[0][0] == 1 and all(w > 25 for w in prof if w),
            "zero blocks survive uniquely")
    edges = [(a,10000) for a,*_ in COVER]+[(1,0)]
    require(edges[0][0] == 0, "cover starts at zero")
    count = 0
    for (_,h,l,i,j,t),L,H in zip(COVER,edges,edges[1:]):
        require(L[0]*H[1]<H[0]*L[1], "cover endpoints")
        q,d,A,B = cover_weights(h,l,i,j,t,x,yx)
        J = Q(int(206*(rho+d)*2**46)+1,2**46)
        threshold = Q(int(negpow(J)[0]*2**96),2**96)
        f = [sum(row[j]*q**(w-j)*(B if w else A)
                 for w,row in prof.items() if row[j])/2**29 for j in range(26)]
        P = [(threshold*comb(25,j//2) if j%2==0 else 0) - 2**25*v
             for j,v in enumerate(convolve(f,f))]
        den = (2**77 * (2**38)**103)**2
        whole = [int(v*den) for v in P]
        require(all(a==v*den for a,v in zip(whole,P)), "cover scaling")
        count += certify_positive(pullback(whole,L,H))
    require(count==20 and len(COVER)==13, "cover interval count")
    print("Zero blocks, intervals",len(COVER),"subintervals",count)
    print("T, fixed error with zero blocks",c,float(c))



# Section 13, same units as COVER.
MIXED_COVER = [
    (0,38,131,0,1,0), (1458,34,107,0,1,0), (2723,37,103,15,62,505),
    (3851,12,31,25,101,374), (4918,56,137,21,82,270), (5844,57,134,24,91,194),
    (6558,47,108,18,67,150), (7090,31,70,3,11,118), (7481,59,132,14,51,100),
    (7692,57,127,27,98,93), (7790,58,129,8,29,89), (7835,9,20,37,134,88),
    (7870,41,91,21,76,86), (7921,51,113,31,112,83), (8017,53,117,38,137,76),
    (8205,31,68,12,43,65),
]


def affine_weight():
    # Five marks are an affine basis, 0 and the four unit vectors.
    marked = (0,1,2,4,8)
    counts = Counter()
    for word in range(32):
        truth = [((i&word).bit_count() ^ (word>>4)) & 1 for i in range(16)]
        counts[sum(truth),sum(truth[i] for i in marked)] += 1
    require(counts == {(0,0):1, (16,5):1, **{(8,j):comb(5,j) for j in range(1,5)}},
            "marked affine words")


def integer_product(a,b):
    c = [0]*(len(a)+len(b)-1)
    for j,x in enumerate(a):
        for k,y in enumerate(b):
            c[j+k] += x*y
    return c


def mixture(prof):
    affine_weight()
    x,yx = circle_pair(145,504)
    b,yb = circle_pair(31,118)
    rho = Q(1612004,10**7)
    c = ((1-b)*rho/2-2*(1-x*b-yx*yb))/(3*(1+b))
    require(c>Q(867751,10**8), "rounded mixed rate")
    edges = [(a,10000) for a,*_ in MIXED_COVER]+[(1,0)]
    require(edges[0][0]==0, "mixture starts at zero")
    count = 0
    for (_,h,l,i,j,t),L,H in zip(MIXED_COVER,edges,edges[1:]):
        require(L[0]*H[1]<H[0]*L[1], "mixed endpoints")
        q,d,A,B = cover_weights(h,l,i,j,t,x,yx)
        # Use unnormalized polynomials with rounded-up coefficients.
        scale = 2**60
        f = [int(scale*sum(row[j]*q**(w-j)*(B if w else A)
                           for w,row in prof.items() if row[j]))+1 for j in range(26)]
        h = [scale]+[int(scale*comb(5,j)*q**(8-j))+1 for j in range(1,5)]
        h.append(int(scale*q**11)+1)
        product = h
        for _ in range(6):
            product = integer_product(product,f)
        lhs = integer_product(product,product)
        # 358-155 = 203, from twelve 29-bit and two 5-bit distributions.
        J = Q(int(1258*(rho+d)*2**46)+1,2**46)
        bound = int(negpow(J)[0]*2**203*scale**14)
        require(len(lhs)==311 and bound>0, "mixed degree and scale")
        P = [(bound*comb(155,j//2) if j%2==0 else 0)-v for j,v in enumerate(lhs)]
        count += certify_positive(pullback(P,L,H))
    require(c==Q(794797649372329,91592778615000000), "mixed rate fraction")
    require(len(MIXED_COVER)==16 and count==17, "mixed directions")
    print("Mixed block cover, pieces",count)
    print("T, fixed error with mixed blocks",c,float(c))


# Section 14. The two mark sets have different sizes.
MARKED_24 = (4,11,17,26,32,33,38,41,57,59,66,68,73,76,78,87,90,96,97,98,101,107,118,119)
NESTED = [
    (0,9,31,0), (1287,6,19,0), (2523,28,79,1), (3653,65,171,2),
    (4648,66,163,2), (5551,69,164,3), (6308,19,44,4), (6865,79,179,4),
    (7244,4,9,5), (7468,64,143,5), (7587,64,143,6), (7633,95,212,6),
    (7669,35,78,6), (7705,31,69,6), (7745,9,20,6), (7800,23,51,6),
    (7886,33,73,7), (8120,53,116,7)
]
STEPS = [(),
    ((29,127,71), (9,38,501), (32,111,0), (32,111,0)),
    ((32,129,26), (32,127,51), (31,120,266), (21,73,9)),
    ((23,88,17), (19,72,31), (26,97,60), (19,69,121)),
    ((11,41,14), (33,122,24), (23,84,44), (19,68,78)),
    ((28,103,12), (26,95,22), (31,112,39), (31,110,56)),
    ((26,95,11), (27,98,20), (22,79,36), (32,113,43)),
    ((35,127,11), (33,119,19), (7,25,34), (35,123,32))
]


def reciprocal_root_above(v, m):
    # Strict upper dyadic bound for v**(-1/m).
    require(v>0 and m in (12,6,4,3), "nested radical")
    d = 2**48
    w = int(d**m/v)
    lo,hi = 0,2*d
    while hi**m<=w:
        hi *= 2
    while hi>lo+1:
        a = (hi+lo)//2
        if a**m<=w:
            lo = a
        else:
            hi = a
    require(lo**m*v <= d**m < hi**m*v, "nested enclosure")
    return Q(hi,d)


def nested_factors(a,c,row,x,yx):
    require(0<a<c and 0<=row<len(STEPS), "nested direction")
    u,yu = circle_pair(a,c)
    W = 2*(u+yu)
    lam = 4*(1-yu)/W
    require(0<lam<1, "nested lambda")
    v,w,s = u,yu,1
    A,B = [Q(1),Q(1)],Q(1)
    for j,(i,l,t) in enumerate(STEPS[row],1):
        require(0<i<l and 0<=t<1000 and 12%j==0, "step")
        h,yh = circle_pair(i,l)
        step = W/(24*(h+yh))
        v,w,s = v+step*h,w+step*yh,s+step
        require(2*(v+w)==(1+Q(j,12))*W, "width")
        p,m = Q(t,1000),12//j
        z = 4*(s-root_above(v*v+w*w,2))/W
        require(0<=z<=4*(s-x*v-yx*w)/W, "saving")
        for r,n in enumerate([103,104]):
            lower = Q(int(m*n*z*2**42),2**42)
            # g is rounded down and A up. Both changes decrease
            # the argument of the decreasing reciprocal root.
            A[r] = reciprocal_root_above((1-p)/A[r]**m+p/negpow(lower)[1],m)
        B *= reciprocal_root_above(1-p,m)
    d = 4*(s-x*v-yx*w)/W
    q = Q(int(negpow(lam)[1]*2**38)+1,2**38)
    return q,d,A,B


def nested(prof,prof24):
    x,yx = circle_pair(731,2535)
    b,yb = circle_pair(79,300)
    rho = Q(1616945,10**7)
    c = ((1-b)*rho/2-2*(1-x*b-yx*yb))/(3*(1+b))
    require(c>Q(8680069,10**9), "rounded nested rate")
    edges = [(a,10000) for a,*_ in NESTED]+[(10000,0)]
    require(edges[0][0]==0, "nested start")
    count = 0
    for (_,u,v,row),L,H in zip(NESTED,edges,edges[1:]):
        require(L[0]*H[1]<H[0]*L[1], "nested endpoints")
        q,d,A,B = nested_factors(u,v,row,x,yx)
        scale = 2**60
        product = [1]
        for a,p,pr in zip(A,[25,24],[prof,prof24]):
            f = [int(scale*sum(r[j]*q**(w-j)*(B if w else a)
                           for w,r in pr.items() if r[j]))+1 for j in range(p+1)]
            product = integer_product(product,f)
        lhs = integer_product(product,product)
        # Two blocks of dimension 29, squared, then subtract 49 marks.
        J = Q(int(414*(rho+d)*2**46)+1,2**46)
        bound = int(negpow(J)[0]*2**67*scale**4)
        require(len(lhs)==99 and bound>0, "nested degree and scale")
        P = [(bound*comb(49,j//2) if j%2==0 else 0)-v for j,v in enumerate(lhs)]
        count += certify_positive(pullback(P,L,H))
    require(len(NESTED)==18 and count==21, "nested pieces")
    require(c==Q(52071332708669657,5998953201756000000), "nested fraction")
    print("Nested cover, pieces",count)
    print("T, fixed error with nested covers",c,float(c))

# Section 15. The probabilities can depend on block length.
DEEP_NESTED = [
    (0,9,31,0), (12868,6,19,0), (25128,17,49,1), (36046,46,121,2),
    (46299,119,293,2), (55512,96,227,3), (63194,105,242,4), (68995,119,270,5),
    (72763,4,9,6), (74802,161,360,6), (76043,13,29,7), (76655,189,421,7),
    (76911,22,49,8), (77120,31,69,8), (77343,143,318,8), (77648,175,389,9),
    (78235,162,359,9), (79678,83,183,10), (82479,193,421,10),
]
DEEP_STEPS = [(),
    (
        (61,281,6176,5427), (62,215,0,0), (62,215,0,0), (62,215,0,0),
        (62,215,0,0), (62,215,0,0), (62,215,0,0), (62,215,0,0),
        (62,215,0,0), (62,215,0,0), (62,215,0,0), (62,215,0,0),
    ),
    (
        (71,290,68,67), (59,240,86,83), (62,251,107,105), (40,161,135,132),
        (1,4,173,169), (82,325,227,223), (64,251,314,310), (53,205,496,490),
        (43,163,2642,2286), (79,274,14,0), (62,215,0,0), (62,215,0,0),
    ),
    (
        (75,292,46,44), (77,299,57,56), (77,298,71,69), (76,293,88,85),
        (80,307,108,106), (49,187,135,133), (67,254,171,168), (67,252,222,219),
        (29,108,304,300), (65,239,469,463), (77,278,1115,1059), (19,66,106,0),
    ),
    (
        (75,283,35,34), (81,305,44,43), (86,323,55,53), (47,176,67,66),
        (67,250,83,81), (88,327,101,99), (56,207,125,123), (43,158,157,154),
        (54,197,200,197), (73,264,266,262), (26,93,384,379), (21,74,458,424),
    ),
    (
        (78,289,30,29), (63,233,38,37), (42,155,47,46), (47,173,58,56),
        (88,323,71,69), (61,223,87,85), (25,91,106,104), (66,239,131,128),
        (5,18,163,160), (75,268,209,206), (24,85,280,276), (2,7,251,266),
    ),
    (
        (46,169,28,27), (3,11,35,34), (50,183,44,43), (43,157,54,52),
        (89,324,66,64), (43,156,80,78), (75,271,98,96), (52,187,120,118),
        (92,329,149,147), (67,238,189,186), (21,74,247,243), (43,150,134,167),
    ),
    (
        (3,11,28,27), (44,161,35,34), (89,325,43,42), (14,51,53,51),
        (49,178,65,63), (79,286,79,77), (33,119,96,94), (56,201,118,115),
        (72,257,146,143), (86,305,184,181), (27,95,239,235), (64,223,101,138),
    ),
    (
        (85,311,27,26), (72,263,34,33), (79,288,42,41), (80,291,52,51),
        (67,243,64,62), (83,300,78,76), (5,18,95,92), (89,319,116,113),
        (85,303,143,140), (24,85,180,177), (68,239,233,230), (79,275,76,116),
    ),
    (
        (77,281,27,26), (73,266,33,32), (11,40,41,40), (78,283,51,50),
        (76,275,62,61), (61,220,76,74), (27,97,92,90), (85,304,113,111),
        (52,185,139,137), (71,251,175,172), (57,200,226,222), (21,73,40,84),
    ),
    (
        (51,185,25,24), (82,297,32,31), (13,47,39,38), (28,101,48,47),
        (87,313,59,58), (75,269,72,70), (61,218,88,86), (77,274,107,104),
        (37,131,131,129), (77,271,163,160), (93,325,160,188), (49,170,0,21),
    ),
]


def root_floor(v, m):
    # The largest multiple of 2^(-56) at most v^(1/m).
    require(v>0 and m>=1, "deep radical")
    d = 2**56
    w = int(v*d**m)
    lo,hi = 0,2*d
    while hi**m<=w:
        hi *= 2
    while hi>lo+1:
        a = (hi+lo)//2
        if a**m<=w:
            lo = a
        else:
            hi = a
    require(lo**m <= w < hi**m, "deep enclosure")
    return Q(lo,d)


def deep_factors(a,c,row,x,yx,steps=DEEP_STEPS):
    require(0<a<c and 0<=row<len(steps), "deep direction")
    u,yu = circle_pair(a,c)
    W = 2*(u+yu)
    lam = 4*(1-yu)/W
    require(0<lam<1, "deep lambda")
    v,w,s = u,yu,1
    A,B = [Q(1),Q(1)],[Q(1),Q(1)]
    for j,(i,l,p1,p2) in enumerate(steps[row],1):
        require(0<i<l and j<=12, "step")
        h,yh = circle_pair(i,l)
        step = W/(68*(h+yh))
        v,w,s = v+step*h,w+step*yh,s+step
        require(2*(v+w)==(1+Q(j,34))*W, "width")
        z = 4*(s-root_above(v*v+w*w,2))/W
        require(0<=z<=4*(s-x*v-yx*w)/W, "saving")
        for r,(n,t) in enumerate([(103,p1),(104,p2)]):
            require(0<=t<10000, "cover probability")
            p = Q(t,10000)
            lower = Q(int(Q(34,j)*n*z*2**42),2**42)
            value = (1-p)*root_floor(1/A[r]**34,j)+p/negpow(lower)[1]
            # A[r] is an upper bound. Thus value bounds the inner sum
            # from below. A positive reciprocal reverses the inequality.
            A[r] = 1/root_floor(value**j,34)
            B[r] /= root_floor((1-p)**j,34)
    d = 4*(s-x*v-yx*w)/W
    q = Q(int(negpow(lam)[1]*2**38)+1,2**38)
    return q,d,A,B


def deep(prof,prof24):
    x,yx = circle_pair(934,3239)
    b,yb = circle_pair(415,1576)
    rho = Q(161694886,10**9)
    c = ((1-b)*rho/2-2*(1-x*b-yx*yb))/(3*(1+b))
    require(c>Q(868018,10**8), "rounded deep rate")
    edges = [(a,100000) for a,*_ in DEEP_NESTED]+[(100000,0)]
    require(edges[0][0]==0, "deep start")
    count = 0
    for (_,u,v,row),L,H in zip(DEEP_NESTED,edges,edges[1:]):
        require(L[0]*H[1]<H[0]*L[1], "deep endpoints")
        q,d,A,B = deep_factors(u,v,row,x,yx)
        scale = 2**60
        product = [1]
        for a,bound_b,p,pr in zip(A,B,[25,24],[prof,prof24]):
            f = [int(scale*sum(r[j]*q**(w-j)*(bound_b if w else a)
                           for w,r in pr.items() if r[j]))+1 for j in range(p+1)]
            product = integer_product(product,f)
        lhs = integer_product(product,product)
        # Two blocks of dimension 29, squared, then subtract 49 marks.
        J = Q(int(414*(rho+d)*2**46)+1,2**46)
        bound = int(negpow(J)[0]*2**67*scale**4)
        require(len(lhs)==99 and bound>0, "deep degree and scale")
        P = [(bound*comb(49,j//2) if j%2==0 else 0)-v for j,v in enumerate(lhs)]
        count += certify_positive(pullback(P,L,H))
    require(len(DEEP_NESTED)==19 and count==24, "deep cover subintervals")
    require(c==Q(1173015548044327122431,135137229808911000000000), "deep cover fraction")
    print("Deep cover, pieces",count)
    print("T, twelve steps",c,float(c))


BIPARTITE = [
    (0, 9, 31, 0, 24140),
    (11837, 21, 67, 0, 21200),
    (24239, 128, 371, 1, 20000),
    (35315, 163, 431, 2, 20000),
    (45498, 215, 532, 2, 20000),
    (54796, 126, 299, 3, 20000),
    (62638, 100, 231, 4, 20000),
    (68506, 73, 166, 5, 20000),
    (72311, 155, 348, 5, 20000),
    (74559, 122, 273, 6, 20000),
    (75849, 211, 471, 7, 19989),
    (76457, 201, 448, 7, 19989),
    (76755, 92, 205, 11, 19989),
    (76935, 97, 216, 11, 19989),
    (77111, 31, 69, 8, 19989),
    (77325, 76, 169, 8, 19989),
    (77693, 248, 551, 9, 20000),
    (78534, 245, 542, 9, 20000),
    (80594, 237, 520, 10, 20000),
    (85675, 157, 338, 10, 20000)
]
BIPARTITE_EXTRA = (
    (97, 355, 27, 26),
    (26, 95, 34, 33),
    (116, 423, 43, 41),
    (58, 211, 52, 51),
    (94, 341, 64, 62),
    (13, 47, 78, 76),
    (123, 443, 95, 93),
    (53, 190, 116, 114),
    (122, 435, 144, 141),
    (94, 333, 181, 178),
    (33, 116, 234, 231),
    (27, 94, 89, 119)
)


def match_bound(f, L, H):
    # Bound the squared numerator / (1+t^2)^p times 2^60.
    # The input coefficients already carry a factor 2^60.
    p = len(f)-1
    num = pullback(integer_product(f, f), L, H)
    den = pullback([comb(p,j//2) if j%2==0 else 0 for j in range(2*p+1)], L, H)
    require(min(den)>0, "strictly positive denominator")
    return max((s*2**60)//t+1 for s,t in zip(num,den))


def prove_pair(fs, bound, L, H, depth=0):
    M, N = [match_bound(f, L, H) for f in fs]
    if M**24*N**25 < bound:
        return 1
    require(depth<26, ("bipartite failed",L,H))
    middle = tuple(a+b for a,b in zip(L,H))
    L, H = tuple(2*a for a in L), tuple(2*a for a in H)
    return (prove_pair(fs, bound, L, middle, depth+1)
            + prove_pair(fs, bound, middle, H, depth+1))


def bipartite(prof, prof24):
    x,yx = circle_pair(473,1640)
    b,yb = circle_pair(64,243)
    rho = Q(161731813,10**9)
    c = ((1-b)*rho/2-2*(1-x*b-yx*yb))/(3*(1+b))
    require(c>Q(86802,10**7), "bipartite rounded rate")
    edges = [(a,100000) for a,*_ in BIPARTITE]+[(100000,0)]
    require(edges[0][0]==0, "bipartite start")
    total = 0
    steps = DEEP_STEPS+[BIPARTITE_EXTRA]
    for (_,u,v,row,h),L,H in zip(BIPARTITE,edges,edges[1:]):
        require(L[0]*H[1]<H[0]*L[1] and h>0, "ordered intervals")
        q,d,A,B = deep_factors(u,v,row,x,yx,steps)
        scale = 2**60
        fs = []
        for a,bnd,p,pr,t in zip(A,B,[25,24],[prof,prof24],[Q(h,20000),Q(20000,h)]):
            f = [int(scale*t**j*sum(r[j]*q**(w-j)*(bnd if w else a)
                         for w,r in pr.items() if r[j]))+1 for j in range(p+1)]
            fs.append(f)
        # After squaring, 2*29*49 - 2*600 = 1642 and 2k/m = 10144.
        # Each maximum contributes three factors of scale from rounding.
        J = Q(int(10144*(rho+d)*2**46)+1,2**46)
        bound = int(negpow(J)[0]*2**1642*scale**(3*49))
        require(bound>0, "scale")
        count = prove_pair(fs, bound, L, H)
        total += count
    require(len(BIPARTITE)==20 and total==40, "bipartite piece count")
    require(c==Q(4766790054119239519,549156689842000000000), "bipartite fraction")
    print("Bipartite cover, pieces",total)
    print("T, matched between types",c,float(c))


if __name__ == "__main__":
    certificate()
    verify_mixed()
    test_twirl()
    tagged()
    multiple_rectangles()
    prof = fixed_profile()
    fixed_marks(prof)
    zero_blocks(prof)
    mixture(prof)
    prof24 = fixed_profile(MARKED_24)
    nested(prof,prof24)
    deep(prof,prof24)
    bipartite(prof,prof24)
    print("PASS")
