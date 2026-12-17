"""Certificate for the magic cat decompositions. Python 3.10+, no dependencies.

Every amplitude in the calculation is a Gaussian dyadic rational. We store
pairs of integers for the exact grouped-word test, with the common denominator
of a coefficient moved to the other side of an equality. The small amplitude
examples only use Gaussian dyadics with fewer than 53 bits of precision.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, log2, prod


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


ROOTS = (1, 1j, -1, -1j)
A = (2, (-1+1j)/2, (-1-1j)/2)
B = (4, -1, -1)
D = (1, 1j, -1j)
BD = tuple(b*d for b, d in zip(B, D))
BINV = tuple(b/d for b, d in zip(B, D))
V = [x for x in product((0, 1), repeat=5) if sum(x) % 2 == 0]


def sign_q(x):
    return (-1)**sum(x[j]*x[k] for j in range(5) for k in range(j))


def sign_r(x):
    return (-1)**sum(x[j]*x[j-1] for j in range(5))


def basis(x):
    return (int(not any(x)), 1, sign_q(x))


def evaluate(c, x):
    return sum(p*q for p, q in zip(c, basis(x)))


def local():
    # Contraction with <00| - i<11|, expressed in exponents of zeta.
    for p, q in product(range(2), repeat=2):
        possible = [z for z in (0, 1) if p == z == q]
        check(len(possible) == int((p+q) % 2 == 0), "edge parity")
        for z in possible:
            check((z+z-2*z) % 8 == 0, "edge phase")
    for y in product((0, 1), repeat=6):
        w = sum(y)
        a = int(w == 0)-1j*int(w == 6)
        b = int(w % 2 == 0)
        c = b*(-1)**comb(w, 2)
        check(A[0]*a+A[1]*b+A[2]*c == b*(1j)**(w//2), "six-bit QPG")
    for x in V:
        g = 1j**(sum(x)//2)
        check(evaluate(A, x) == g, "five-bit slice")
        check(evaluate(B, x) == sign_r(x)*(1+sign_q(x)), "five-cycle")
        for z in (0, 1):
            y = tuple(bit ^ z for bit in x)
            check(sum(y) % 2 == z, "reset the tag")
            val = (-1j)**z * 1j**((sum(y)+z)//2)
            check(val == (g if z == 0 else -g.conjugate()), "contraction")
    for j in range(3):
        check(A[j].conjugate() == A[j]*D[j], "fourth root phase")
        check(BINV[j]*D[j] == B[j] and B[j]*D[j] == BD[j], "same ratio")
    print("All local identities passed")


def small_example():
    # Replace 11+11 leaves by 1+1, retain the tag and use a nonreal mu.
    mu = (1-1j)/4
    lam = -1j
    for x, y in product(V, repeat=2):
        left = 1j**((sum(x)+sum(y))//2)
        expected = (left, lam*left.conjugate())
        tag0 = mu*evaluate(B, x)*evaluate(BINV, y)
        tag1 = mu*lam*evaluate(BD, x)*evaluate(B, y)
        for j, k in product(range(3), repeat=2):
            coeff = A[j]*A[k] - mu*B[j]*BINV[k]
            term = coeff*basis(x)[j]*basis(y)[k]
            tag0 += term
            tag1 += term*lam*D[j]*D[k]
        check(expected == (tag0, tag1), "two-leaf reconstruction")
    print("Two leaves: both branches at every input passed")


def mul(x, y):
    a, b = x
    c, d = y
    return a*c-b*d, a*d+b*c


def pair(z):
    a, b = int(z.real), int(z.imag)
    check(a+1j*b == z, "integrality")
    return a, b


def scale(x, n):
    return x[0]*n, x[1]*n


def tensor(coefficients, counts):
    out = (1, 0)
    for x, n in zip(coefficients, counts):
        for _ in range(n):
            out = mul(out, pair(x))
    return out


def half_counts(n, first):
    half = []
    for i in range(n+1):
        for j in range(n-i+1):
            counts = (i, j, n-i-j)
            multiplicity = comb(n, i)*comb(n-i, j)
            coeff = tensor([2*x for x in A], counts)  # 2^n times a_t
            h0 = tensor(B if first else BINV, counts)
            h1 = tensor(BD if first else B, counts)
            half.append((coeff, h0, h1, multiplicity))
    check(sum(item[-1] for item in half) == 3**n, "half total")
    return half


def certificate():
    # Five internal vertices, with four internal edges and 22 leaves.
    leaves = 6*5-2*4
    qubits = 6*(leaves+5)-2*(leaves+4)
    check(leaves == 22 and qubits == 110, "tree size")
    lam = (-1j)**(5+4)*(-1)**leaves
    check(lam == -1j, "shared phase")
    zeros = total = 0
    ratios = Counter()
    for l, r in product(half_counts(11, True), half_counts(11, False)):
        a, b, c = [mul(l[i], r[i]) for i in range(3)]
        times = l[-1]*r[-1]
        # Everything below is scaled by 2^22. mu*2^22 = 128*(1-i).
        def subtract_mu(x, y):
            z = mul((128, -128), y)
            return x[0]-z[0], x[1]-z[1]
        out0 = subtract_mu(a, b)
        out1 = mul(pair(lam), subtract_mu((a[0], -a[1]), c))
        total += times
        if out0 == (0, 0):
            check(out1 == (0, 0), "both coefficients vanish")
            zeros += times
        else:
            good = [z for z in ROOTS if mul(pair(z), out0) == out1]
            check(len(good) == 1, "surviving tag must be a stabilizer")
            ratios[good[0]] += times
    closed = comb(22, 15)*sum(comb(15, j) for j in range(3, 16, 4))
    check(zeros == closed == 1_408_011_264, "zero count")
    check(total == 3**22 == sum(ratios.values())+zeros, "word total")
    cost = (3**5-1)*3**22 + sum(ratios.values()) + 2*6**11
    check(cost == 7_624_915_067_835 < 3**27, "strict saving")
    print("Cancelled", zeros, "words. Remaining tag counts", dict(ratios))
    print("Cost", cost, "saving", 3**27-cost)
    print("Exponent for display only", log2(cost)/108, "vs", log2(3)/4)


def conjugate_trick():
    # Two groups of two with one position in each half. This exhausts the
    # word identities, tag complement map and the relative phase in (6).
    mu = (1+1j)/8
    for t in product(range(3), repeat=4):
        a = prod(A[x] for x in t)
        h = prod((B if j % 2 == 0 else BINV)[x] for j, x in enumerate(t))
        d = prod(D[x] for x in t)
        f = mu*h+mu.conjugate()*h.conjugate()/d
        check(d*a == a.conjugate(), "word phase")
        for z in product((0, 1), repeat=2):
            tag = (-1j)**sum(z)
            dz = prod(D[x]**z[j//2] for j, x in enumerate(t))
            dc = prod(D[x]**(1-z[j//2]) for j, x in enumerate(t))
            correction = mu*h*dz+(mu*h*dc).conjugate()
            check(f*dz == correction, "complementary tag coefficients")
            check(a*dz*tag == ((a-f)*dz+correction)*tag, "reconstruction")
    for z in product((0, 1), repeat=5):
        for c in (1, 1j, 1+1j, 1-1j):
            first = (-1j)**sum(z)*mu*c
            second = (-1j)**(5-sum(z))*(mu*c).conjugate()
            check(second/first in ROOTS, "phase on complementary strings")
    print("Two-correction identities and tag phases passed")


def histogram(n):
    result = [1, 0, 0, 0]
    for _ in range(n):
        result = [sum(result[(r-j) % 4] for j in (0, 1, 3)) for r in range(4)]
    return result


def fifteen():
    u = (-1, 1j, -1, -1j)
    v = (0, 1+1j, 0, 1-1j)
    e = ((2, 0, 0, 0), (0, -2-2j, -2j, 0),
         (0, -2j, 2, 2j), (0, 0, 2j, -2+2j))
    M, Q = histogram(7), histogram(8)
    check(M == [547, 547, 546, 547], "seven")
    check(Q == [1641, 1640, 1640, 1640], "eight")
    cost_u = sum(M[j] for j in range(4) if u[j])*2**8
    cost_v = sum(Q[j] for j in range(4) if v[j])*2**7
    cost_e = 0
    for r, s in product(range(4), repeat=2):
        check(u[r]+v[s]+e[r][s] == ROOTS[(r+s) % 4], "residual table")
        for c in (u[r], v[s], e[r][s]):
            check(not c or c.conjugate()/c in ROOTS, "conjugate ratio")
        if e[r][s]:
            cost_e += M[r]*Q[s]
    check((cost_u, cost_v, cost_e) == (559872, 419840, 7172267), "costs")
    return cost_u+cost_v+cost_e


def grouped():
    # Compute 2^30 Z over all words by Gaussian integer multiplication.
    values = Counter({(1, 0): 1})
    for _ in range(30):
        new = Counter()
        for old, n in values.items():
            for q in [(1, 0), (1, 1), (1, -1)]:
                new[mul(old, q)] += n
        values = new
    check(sum(values.values()) == 3**30, "all thirty-letter words")
    # 2^30 mu = 512(1+i). Test |Z|^2 = 2 Re(mu*conj(Z)) at this scale.
    matches = {(x, y): n for (x, y), n in values.items()
               if x*x+y*y == 1024*(x+y)}
    check(matches == {(1024, 0): 7891503459840, (0, 1024): 7876120412160,
                      (1024, 1024): 7508392320000}, "zeros by product")
    N = sum(comb(30, p)*comb(p, j) for p, d in [(20, 0), (20, 2), (21, 1)]
            for j in range(p+1) if (2*j-p) % 8 == d)
    check(N == sum(matches.values()) == 23276016192000, "zeros by types")
    cost = 2**20*fifteen()
    H = 3**30-N+cost
    check(cost == 8547969531904 and H == 191163085434553, "five copies")
    check(2**5*H < 1437**5 and 4353**125 < 2**1511, "rate < 0.396")
    print("Grouped cancellation count", N, "cost", cost, "H", H)
    print("Grouped exponent for display only", log2(1458+H**0.2)/28)



def square_cost(h):
    # i^(r+s) = -1 + v_r + v_s + e_rs
    u = (0, 1+1j, 0, 1-1j)
    counts = histogram(h)
    e_cost = 0
    for r,s in product(range(4), repeat=2):
        remainder = ROOTS[(r+s) % 4] + 1 - u[r] - u[s]
        for c in (u[r],u[s],remainder):
            check(not c or c.conjugate()/c in ROOTS, "fourth root")
        if remainder:
            e_cost += counts[r]*counts[s]
    return 2**(2*h) + 2*(counts[1]+counts[3])*2**h + e_cost


def path_count(k, p, diagonal):
    # 2^k times the correction coefficient is 2^(p/2-1)(1+i) or 2^(p/2-1).
    x = 2**(p//2)
    products = Counter({(1,0): 1})
    for _ in range(k):
        new = Counter()
        for (a,b), c in products.items():
            new[a,b] += c
            new[a-b,a+b] += c
            new[a+b,b-a] += c
        products = new
    check(sum(products.values()) == 3**k, "path type count")
    c1 = sum(v for (a,b), v in products.items()
             if a*a+b*b == x*(a+diagonal*b))
    wanted = [(p,0),(p,2),(p+1,1)] if diagonal else [(p,0),(p-1,1),(p-1,7)]
    c2 = sum(comb(k,h)*comb(h,j) for h,d in wanted
             for j in range(h+1) if (2*j-h) % 8 == d)
    check(c1 == c2, "path zeros")
    return c1


def paths():
    tables = {2*h:square_cost(h) for h in (4,5,6)}
    check(tables == {8:4777,10:38235,12:316045}, "improved phase costs")
    tables[36] = tables[12]**3
    def price(k, n, p, diagonal):
        count = path_count(k, p, diagonal)
        correction = 2**(k//2+n)*tables[k//2]
        return Q(3**k - count + correction, 3**k)
    # The first entry is the empty run. Units are 10^-8.
    a = [Q(t,10**8) for t in [100000000,99722729,96929755,94464679,
                              90501707,88372682,88319051]]
    beta = Q(98966930,10**8)
    for j,n,p,d in [(1,18,48,1),(2,3,16,1),(3,2,16,1),
                    (4,1,12,0),(5,1,14,0),(6,1,16,1)]:
        check(price(4*j*n,n,p,d) <= a[j]**n, "path factor")
    check(price(20,2,14,0) <= a[2]*a[3]*beta, "two and three")
    a.extend([a[3]*a[4], a[4]*a[4]])
    rate = Q(996115,10**6)
    for t in (2,3):
        v = [w*(beta if j==t else 1) for j,w in enumerate(a)]
        z = 1/(3*rate)
        series = 2*(sum(w*z**(j+1) for j,w in enumerate(v[:8]))
                    + v[8]*z**9/(1-z))
        print("Sum for discounted length", t, float(series))
        check(series < 1, "path series")
    check((3**5*rate)**1250 < 2**9899, "path exponent < 0.39596")
    print("Path exponent for display only", log2(3**5*float(rate))/20)



def six_basis(y):
    s = sum(y)
    return (int(s == 0)-1j*int(s == 6), int(s%2 == 0),
            (-1)**(s//2)*int(s%2 == 0))


def alternative(y):
    # Positions 1 and 2 are the ports. Last two bits are the free pair.
    a,b = y[-2:]
    _,even,quad = six_basis(y)
    u = (-1)**(a*b+a+b)
    extra = int(all(y[:4]) and a == b)*1j**a
    return u*even, u*quad, extra


def alternating():
    pairs = []
    for y in product(range(2), repeat=6):
        rev = tuple(1-bit for bit in y)
        s = six_basis(y)
        flipped = tuple(-1j*v.conjugate() for v in six_basis(rev))
        check(all(v == u/d for u,v,d in zip(s,flipped,D)), "mirror on A,B,K")
        r = alternative(y)
        rbar = tuple(-1j*v.conjugate() for v in alternative(rev))
        for terms, coeffs, forced in ((r,B,1),(rbar,BINV,0)):
            check(terms[0]+terms[1]-4*terms[2] == sum(x*z for x,z in
                  zip(s,coeffs)), "new decomposition")
            check(not terms[2] or all(t==forced for t in y[:4]), "fixed ports")
        pairs.append((r,rbar))
    check(sum(bool(r[2]) for r,_ in pairs) == 2, "exceptional support")
    for j in range(2):
        check({2*A[t]/h for t,h in enumerate((B,BINV)[j])} ==
              {1,1+1j,1-1j}, "ratio alphabet")
    # Path count using the two types of final letter.
    ordinary, special = 2, 1
    for n in range(2,39):
        ordinary, special = 2*(ordinary+special), ordinary
        if n <= 9:
            by_words = sum(all(a != 2 or b != 2 for a,b in zip(w,w[1:]))
                           for w in product(range(3),repeat=n))
            check(ordinary+special == by_words, "short path enumeration")
    price = ordinary+special
    n = 38
    count = path_count(n,26,0)
    check(count == 136304955572502528, "alternating cancellations")
    check(price == 41584381386555392, "alternating price")
    bound = 3**n - count + price
    check(bound == 1256131143487044953, "C154 bound")
    check(bound**125000 < 2**(19*395551), "exponent < 0.395551")
    print("Alternating path", price, "terms replaced", count, "C154 <=", bound)
    print("Alternating exponent for display only", log2(bound)/(4*n))



def conditional(x):
    # Five free bits. Position 1 is the next port.
    s = sum(x)
    left = int(s == 0)-int(s == 4 and x[0]*x[1] == 0)
    w = int(x == (1,1,0,0,0))
    right = int(s == 4 and x[0]*x[1] == 1)
    return left+w, -right-w


def adaptive():
    for x in product((0,1),repeat=5):
        parts = conditional(x)
        value = sum(u*v for u,v in zip(B,six_basis((0,)+x)))
        check(2*sum(parts) == value, "conditional identity")
        check(not parts[1] or x[0] == 1, "fixed outgoing bit")
        mirror = tuple(1-b for b in x)
        partner = sum(u*v for u,v in zip(BINV,six_basis((1,)+mirror)))
        check(-2j*sum(parts) == partner, "mirrored conditional identity")
    for j in range(2):
        supp = [x for x in product((0,1),repeat=5) if conditional(x)[j]]
        check(len(supp)==4 and all(sum(z)%2 == 0 for z in zip(*supp)),
              "affine plane")
    free, fixed = 1,0
    for k in range(1,25):
        free, fixed = 2*free+fixed, free+fixed
        if k <= 9:
            states = [False]
            for _ in range(k):
                states = [l for prior in states for l in
                          ((False,True) if prior else (False,False,True))]
            check(sum(states)==fixed and len(states)==free+fixed,
                  "branch count")
    count = path_count(24,16,1)
    check((count,free+fixed) == (35579491200,12586269025), "adaptive count")
    cost = 3**24 - count + free + fixed
    check(cost == 259436314306, "C98 bound")
    check(cost**6250 < 2**(3*78993), "exponent < 0.394965")
    print("Adaptive path", free+fixed, "terms replaced", count, "C98 <=",cost)
    print("Adaptive exponent for display only", log2(cost)/96)


MASKS = [int(s,16) for s in """
000636 0018c3 001b18 00618c 00c01b 0181b0
01b600 03006c 030303 063006 06c0c0 0c0360
0c6c00 1800d8 18c300 1b1800 303030 318006
360600 600c60 636000 6c000c 800c0d 806061
8d8001 b00181 c006c0 c0d800 c60030 d80006
""".split()]


def zeros(h, m):
    total = 0
    for j in range(h+1):
        a,b = tensor((1+1j,1-1j), (j,h-j))
        if 64*(4-3*m)*(a+b) == 2**h:
            total += comb(h,j)
    return total


def subset_count(masks,n):
    check(len(masks)==len(set(masks))==n, "mask count")
    for mask in masks:
        check(0 < mask < 1<<24 and mask.bit_count()==6, "six sites")
        live = [i for i in range(24) if not (mask>>i)&1]
        check(all((j-i)%2 for i,j in zip(live,live[1:])), "alternation")
    tables = [[zeros(h,m) for m in range(n+1)] for h in range(25)]
    count = sum(comb(24,h)*row[0] for h,row in enumerate(tables))
    check(count==35579491200, "starting count")
    # Count cancellations as we increment the number of hits for each Z.
    hits = bytearray(1<<24)
    for mask in masks:
        complement = ((1<<24)-1) ^ mask
        x = complement
        while True:
            Z = x | mask
            m = hits[Z]
            row = tables[24-Z.bit_count()]
            count += row[m+1] - row[m]
            hits[Z] += 1
            if not x:
                break
            x = (x-1) & complement
    return count


def masked():
    count = subset_count(MASKS,30)
    check(count==36992271712, "cancellations after all overlaps")
    free, fixed = 1,0
    for _ in range(18):
        free, fixed = 2*free+fixed, free+fixed
    check(free+fixed==39088169, "filtered correction")
    cost = 3**24 - count + 12586269025 + 30*(free+fixed)
    check(cost==259196178864, "filtered C98")
    check(cost**31250 < 2**(3*394951), "exponent < 0.394951")
    print("Thirty masks, terms replaced", count, "C98 <=", cost)
    print("Filtered exponent for display only", log2(cost)/96)


def rotated():
    seeds = [0x01806c, 0x006303, 0x031803, 0x0006c6,
             0x006c0c, 0x0018d8, 0x00c630, 0x036060]
    masks = [((s<<r)|(s>>(24-r))) & ((1<<24)-1)
             for s in seeds for r in (0,6,12,18)]
    total = subset_count(masks,32)

    unions = Counter()
    def count(U, j, start):
        if U.bit_count()>12:
            return
        unions[j,U.bit_count()] += 1
        for a in range(start,len(masks)):
            count(U|masks[a],j+1,a+1)
    count(0,0,0)
    check(unions=={(0,0):1,(1,6):32,(2,9):8,(2,10):258,(2,11):132,
                   (2,12):98,(3,11):16,(3,12):216,(4,12):2}, "union table")
    def delta(h,j):
        return sum((-1)**(j-d)*comb(j,d)*zeros(h,d) for d in range(j+1))
    manual = sum(v*comb(24-s,h)*delta(h,j) for (j,s),v in unions.items()
                 for h in range(12,25-s))
    check(total==manual==37071830016, "rotations, two cancellation counts")
    cost = 3**24 - total + 12586269025 + 32*39088169
    check(cost==259194796898,"rotated sets")
    check(cost**62500 < 2**(3*789901), "exponent < 0.3949505")
    print("Rotated sets, terms replaced",total,"C98 <=",cost)
    print("Exponent for display only",log2(cost)/96)



# The two-block certificate. Pairs in this table are 8*z and 8*f(z).
TWO_BLOCK_RULE = {
    (-16, 0): (24, 0), (-8, -8): (0, 0), (-8, 0): (0, 16),
    (-8, 8): (8, 0), (-4, 0): (12, -12), (-2, 0): (10, -10),
    (0, -16): (48, 0), (0, -8): (16, 0), (0, -4): (0, 0),
    (0, -2): (-8, 0), (0, 2): (-6, 6), (0, 4): (4, 0),
    (0, 16): (-8, 0), (0, 32): (-24, 0), (1, -1): (-10, 0),
    (2, -2): (-12, 0), (2, 0): (-12, 0), (4, -4): (8, 0),
    (4, 0): (0, 4), (16, 0): (0, -8), (16, 16): (-24, 0),
    (32, 0): (0, -48), (32, 32): (-80, 0),
}


def rule16(x, y):
    # Input and output scaled by 16, so every pair is integral.
    a = 16-x-y
    if x % 2 == y % 2 == 0 and (x//2, y//2) in TWO_BLOCK_RULE:
        u, v = TWO_BLOCK_RULE[x//2, y//2]
        return 2*u, 2*v
    return a, (a if y == 0 else -a)


def block_histogram():
    # Start at 256. Multipliers 1 and (1 +/- i)/2.
    hist = Counter({(4096, 0): 1})
    for _ in range(24):
        nxt = Counter()
        for (x, y), n in hist.items():
            check((x+y) % 2 == 0, "exact integer update")
            nxt[x, y] += n
            nxt[(x-y)//2, (y+x)//2] += n
            nxt[(x+y)//2, (y-x)//2] += n
        hist = nxt
    check(sum(hist.values()) == 3**24, "all first-block words")
    check(all((2*r, 2*s) in hist for r, s in TWO_BLOCK_RULE), "rule support")
    return hist


def branch_cost(k):
    a, b = 1, 0
    for _ in range(k):
        a, b = 2*a+b, a+b
    return a+b


def coupled():
    hist = block_histogram()
    nonzero = zeros = 0
    for (x, y), n in hist.items():
        p, q = rule16(x, y)
        check(p*q == 0 or abs(p) == abs(q), "fourth-root pairing")
        if p or q:
            nonzero += n
        for (u, v), m in hist.items():
            a, b = rule16(u, v)
            if x*(u+v) + y*(u-v) + p*u+q*v + x*a+y*b == 16**2:
                zeros += n*m
    check(nonzero == 227401769313, "nonzero corrections per side")
    check(zeros == 21066482063432995112704, "two-block cancellations")
    check(branch_cost(48) == 135301852344706746049, "long correction")
    cost = 3**48 - zeros + 2*nonzero*branch_cost(24) + branch_cost(48)
    check(cost == 64559542556453036356356, "C194 cost")
    check(cost**156250 < 2**11839539, "exponent < 0.3946513")
    print("Coupled blocks, groups", len(hist), "cancelled words", zeros)
    print("C194 <=", cost, "exponent for display only", log2(cost)/192)



# Section 13. Each key and each value in these tables is 16 times
# the corresponding pair. The rule functions return 32 times the value.
F23 = {
    (-64,-64): (40,-40), (-64,0): (48,-80), (-64,64): (56,-24),
    (-32,-32): (12,36), (-16,-16): (16,-16), (-16,0): (0,16),
    (-8,0): (0,-24), (-8,8): (0,8), (-4,-4): (0,20),
    (-2,-2): (18,0), (0,-128): (-72,72), (0,-64): (0,80),
    (0,-32): (0,48), (0,-16): (16,0), (0,-8): (-12,12),
    (0,-4): (0,20), (0,-2): (-9,9), (0,2): (-7,7),
    (0,4): (-4,-20), (0,8): (-20,-12), (0,32): (-32,-48),
    (0,128): (0,-112), (2,-2): (-10,18), (4,-4): (10,-2),
    (4,0): (-10,-22), (4,4): (12,0), (8,-8): (24,0),
    (8,0): (12,-8), (8,8): (-8,-16), (32,-32): (0,48),
    (32,0): (0,16), (32,32): (-8,-16), (64,0): (-40,8),
    (64,64): (-24,24), (128,0): (-72,88),
}
G25 = {
    (-64,-64): (64,-16), (-64,0): (8,24), (-64,64): (0,-80),
    (-32,0): (0,32), (-16,-16): (16,-16), (-16,16): (16,16),
    (-8,-8): (0,24), (-8,8): (0,-24), (-4,-4): (-20,20),
    (-4,4): (0,-20), (-2,2): (0,-18), (0,-128): (-104,-120),
    (0,-64): (-56,-72), (0,-16): (8,-8), (0,8): (-4,-20),
    (0,16): (8,8), (0,64): (80,-16), (4,-4): (-24,-12),
    (4,4): (6,-6), (8,-8): (4,4), (8,0): (20,12),
    (8,8): (-8,-16), (32,-32): (-80,16), (32,32): (16,-16),
    (64,-64): (-72,-24), (64,64): (0,-48), (128,0): (-40,72),
}
# Offsets in the other block, in units of 1/32.
SHIFT25 = {(-32,32): (24,0), (32,0): (24,-24), (0,-64): (0,-120)}
SHIFT23 = {(-8,8): (0,60)}


def rule32(n, label):
    x, y = label
    table = F23 if n == 23 else G25
    if label in table:
        u, v = table[label]
        return 2*u, 2*v
    if n == 23:
        return 16-y, 16-y
    return 32-2*x, 0


def hits_by_weight(n):
    # Every mask consists of disjoint dimers. A dimer across the cut
    # deletes one letter at each end and the signs still alternate.
    seeds = [(3,10)] + ([(5,13)] if n == 25 else [])
    masks = {sum(1 << ((j+i) % n) for j in (0,1,r,r+1,s,s+1))
             for r, s in seeds for i in range(n)}
    check(len(masks) == n*len(seeds), "distinct six-site masks")
    hits = bytearray(1 << n)
    for mask in masks:
        rest = [i for i in range(n) if not (mask >> i) & 1]
        check(len(rest) == n-6 and all((a-b) % 2 for a,b in zip(rest,rest[1:])),
              "remaining sites alternate")
        extra = ((1<<n)-1) ^ mask
        part = extra
        while True:
            hits[part | mask] += 1
            if part == 0:
                break
            part = (part-1) & extra
    H = [[0]*(len(masks)+1) for _ in range(n+1)]
    for a, h in enumerate(hits):
        H[n-a.bit_count()][h] += 1
    check(all(sum(row) == comb(n,j) for j,row in enumerate(H)), "A-set count")
    return H


def grouped_words(n, hist):
    # m[z][r] counts the words of label z with r masks in their A-set.
    m = {}
    for h, row in enumerate(hist):
        for j in range(h+1):
            d = (2*j-h) % 8
            t = 1 << ((n+2)//3+4-(h+1)//2)
            x, y = [(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)][d]
            label = x*t, y*t
            dst = m.setdefault(label, Counter())
            for r, a in enumerate(row):
                if a:
                    dst[r] += a*comb(h,j)
    check(sum(sum(c.values()) for c in m.values()) == 3**n, "all words")
    return m


def kind(v):
    p, q = v
    if p == q == 0:
        return 0
    return 1 if p*q == 0 or abs(p) == abs(q) else 2


def weighted():
    A = grouped_words(23, hits_by_weight(23))
    B = grouped_words(25, hits_by_weight(25))
    check((len(A),len(B)) == (90,98), "label counts")
    check(len(F23)==35 and len(G25)==27 and F23.keys()<=A.keys()
          and G25.keys()<=B.keys(), "rule exceptions")
    check(SHIFT25.keys()<=A.keys() and SHIFT23.keys()<=B.keys(), "shift labels")
    check(all(kind(v)==1 for v in [*SHIFT25.values(), *SHIFT23.values()]),
          "all mask phases allowed")
    total = 0
    before = 0
    for z, row in A.items():
        x,y = z
        p,q = rule32(23,z)
        r,s = SHIFT25.get(z,(0,0))
        for w, col in B.items():
            u,v = w
            a,b = rule32(25,w)
            t,l = SHIFT23.get(w,(0,0))
            # All terms have common denominator 512.
            val = x*(u-v)+y*(u+v) + p*u+q*v + a*x+b*y
            if val == 512:
                before += sum(row.values())*sum(col.values())
            for i, c in row.items():
                for j, d in col.items():
                    if val + i*(t*x+l*y) + j*(r*u+s*v) == 512:
                        total += c*d
    check(before == 22545014234940976461696, "before conditional masks")

    def tally(n, hist, k):
        return sum(sum(row.values()) for z,row in hist.items() if kind(rule32(n,z)) == k)
    free = tally(23,A,1), tally(25,B,1)
    extra = tally(23,A,2), tally(25,B,2)
    check(free == (60344131979,573132686883), "ordinary row counts")
    check(extra == (21749089984,171370725760), "encoded row counts")
    price = 50*branch_cost(19)*sum(sum(A[t].values()) for t in SHIFT25)
    price += 23*branch_cost(17)*sum(sum(B[t].values()) for t in SHIFT23)
    check(total-before-price == 7667097905382633600, "conditional mask saving")
    r0 = (3**48 - total + price + branch_cost(48)
          + free[0]*branch_cost(25) + free[1]*branch_cost(23))
    r1 = extra[0]*branch_cost(25) + extra[1]*branch_cost(23)
    check((r0,r1) == (62092830844559293555843,1540529742949037530176),
          "two kinds of branches")
    q = Q(13160741,10**7)
    check(q**4 > 3 and (r0 + q*r1)**625 < 2**47352,
          "weighted exponent below 0.3946")
    print("C194 with one-qubit controls, cancellations", total, "masks cost", price)
    print("Branches",r0,r1,"exponent for display only",log2(r0+3**.25*r1)/192)



# Section 14. In each entry the first two pairs are labels z and z',
# multiplied by 16. The two dictionaries hold 512 D and 512 E at the
# 25-site labels (keys multiplied by 16). Missing values are zero.
COUPLINGS = [
    ((8,-8), (-32,-32), {
        (-64,-64): (960,960), (-32,-32): (-576,576), (-32,0): (1920,-9600),
        (-8,8): (480,-2400), (0,-32): (-960,960), (0,32): (2880,-2880),
        (8,8): (-480,-480), (32,0): (-576,576),
    }, {
        (-32,0): (-640,-640), (-16,0): (-2880,2880), (-16,16): (-1152,1152),
        (-8,8): (1920,0), (-4,-4): (-640,0), (0,8): (1600,0),
        (0,16): (-576,576), (8,-8): (-1920,0), (8,8): (1280,0),
        (16,-16): (-1152,-1152), (16,0): (-576,-576), (128,0): (-11520,11520),
    }),
    ((-32,32), (0,8), {
        (-16,-16): (4608,0), (-16,0): (2880,2880), (-4,4): (1920,1920),
        (0,-32): (3840,3840), (0,-16): (2304,2304), (8,-8): (1280,1280),
        (8,0): (1440,1440), (16,0): (768,768),
    }, {
        (-256,0): (-15360,-7680), (-64,0): (-3840,-1920), (-32,-32): (1536,-4608),
        (-32,0): (-3072,0), (-8,-8): (384,-1152), (-8,0): (768,0),
        (-4,0): (768,384), (-4,4): (-3456,-2304), (0,8): (2880,0),
        (4,-4): (0,-3456), (4,0): (1920,0), (8,0): (1152,576),
        (8,8): (2304,1152), (16,0): (768,-2304), (32,0): (768,-768),
        (32,32): (1152,-1152),
    }),
    ((64,0), (-4,-4), {
        (-32,-32): (-4800,4800), (-32,32): (-5760,5760), (-16,0): (-2400,7200),
        (-16,16): (-640,0), (0,-8): (-1200,3600), (0,16): (-320,0),
        (0,128): (5760,-5760), (8,-8): (128,0), (8,8): (1280,-3840),
        (16,0): (960,0), (32,32): (320,-960), (64,0): (-3840,0),
        (64,64): (-2304,0), (128,0): (4800,0),
    }, {
        (-64,0): (768,0), (-32,-32): (4800,4800), (-16,-16): (2880,192),
        (-16,0): (1920,0), (-8,8): (0,-192), (-4,4): (480,0),
        (0,-16): (2880,576), (0,-8): (2880,0), (0,64): (0,-4608),
        (8,-8): (2400,2400), (8,8): (0,192), (32,-32): (0,4608),
        (64,0): (1600,1600),
    }),
    ((-8,0), (0,64), {
        (-32,0): (2304,0), (-32,32): (2304,0), (-8,8): (1152,0),
        (0,8): (384,768), (8,-8): (-1920,0), (8,8): (384,768),
        (32,32): (0,-2304), (64,64): (-4608,0),
    }, {
        (-64,0): (-768,-768), (-32,-32): (-2688,3072), (-32,0): (-1536,-6144),
        (-16,0): (-1344,1536), (-16,16): (-768,-3072), (-8,-8): (0,-5760),
        (-2,-2): (-288,1152), (0,-4): (-144,1152), (4,4): (0,2880),
        (8,8): (0,5760), (32,-32): (2688,-3072), (64,64): (2304,2304),
    }),
    ((64,-64), (-64,-64), {
        (-64,64): (3840,-11520), (-32,-32): (11520,-34560), (-32,32): (-3840,-3840),
        (-16,-16): (9216,-23040), (-16,0): (-5760,-5760), (-16,16): (-7680,-7680),
        (-8,0): (4800,-14400), (-8,8): (4608,-11520), (0,-64): (-11520,-11520),
        (0,-16): (5760,-17280), (0,-8): (0,-9600), (0,16): (1920,1920),
        (4,4): (11520,0), (8,-8): (-1280,-1280), (64,0): (-3840,11520),
    }, {
        (-32,32): (-19200,19200), (-16,-16): (4608,0), (-16,0): (0,11520),
        (-8,-8): (-3840,3840), (-4,4): (-8640,-5760), (0,-16): (2304,0),
        (0,-8): (0,5760), (0,4): (0,8640), (0,8): (0,-5760),
        (0,32): (-15360,0), (64,0): (0,11520),
    }),
    ((0,-64), (-64,0), {
        (-64,0): (1280,-2816), (-32,-32): (-4608,0), (0,-64): (3840,-3840),
        (0,-8): (-3840,0), (0,-4): (0,2688), (0,64): (11520,-11520),
        (8,-8): (0,6912), (16,-16): (-7680,16896), (16,0): (-3840,8448),
        (32,-32): (-11520,11520),
    }, {
        (-16,0): (5120,-17920), (-16,16): (11520,-11520), (-8,0): (9600,-9600),
        (-8,8): (1536,-5376), (-4,-4): (-5760,5760), (-2,2): (768,-2688),
        (0,-32): (1280,1280), (0,8): (-1920,-1920), (0,16): (3072,-10752),
        (0,64): (16896,-59136), (4,-4): (-6144,6144), (4,0): (6720,-6720),
        (4,4): (1536,-5376), (32,32): (4608,-16128), (64,0): (-7680,26880),
    }),
    ((64,64), (-64,64), {
        (-64,0): (19200,0), (-32,0): (5120,0), (-32,32): (11520,11520),
        (-16,-16): (-12800,0), (-16,0): (5760,5760), (-8,0): (28800,0),
        (0,-16): (-6400,0), (0,16): (11520,0), (0,128): (19200,0),
        (8,-8): (9600,0), (64,0): (-11520,-11520),
    }, {
        (-64,64): (0,-38400), (-32,-32): (-19200,-19200), (-32,32): (-11520,-11520),
        (-16,-16): (0,-23040), (-16,0): (-9600,-9600), (-16,16): (-1536,-1536),
        (-8,8): (0,-11520), (-4,-4): (0,20160), (0,-64): (11520,-34560),
        (0,-16): (0,-11520), (0,8): (2880,-8640), (0,16): (2304,0),
        (0,64): (57600,0), (0,128): (11520,11520), (2,2): (0,-10080),
        (8,-8): (1536,0), (8,0): (1920,-1920), (32,-32): (19200,19200),
        (64,0): (0,38400),
    }),
    ((0,4), (128,0), {
        (-512,0): (-23808,-23808), (-256,0): (-11520,-11520), (-128,-128): (-6912,-6912),
        (-128,128): (23040,-23040), (-64,64): (49600,6400), (-32,-32): (-3456,-1152),
        (-8,0): (2400,-2400), (-8,8): (4800,-4800), (0,-32): (-3200,3200),
        (0,-8): (672,672), (0,16): (864,-864), (0,64): (1728,1728),
        (4,4): (3600,1440), (8,-8): (1008,1008), (8,8): (4320,1440),
        (16,0): (2880,-2880), (16,16): (1728,-1728), (32,32): (2880,2880),
        (64,0): (3840,-3840), (128,-128): (-16128,-16128),
    }, {
        (-128,0): (33600,-33600), (-16,16): (576,-7488), (-8,-8): (192,1536),
        (0,-16): (672,-672), (0,-8): (2800,-2800), (0,16): (288,-3744),
        (4,4): (144,-1872), (8,8): (1440,1440), (16,-16): (-1344,1344),
        (16,0): (-672,672), (32,-32): (14400,28800),
    }),
    ((4,0), (-4,0), {
        (-16,-16): (320,1120), (-16,16): (-448,-1568), (0,-16): (160,560),
        (0,16): (-608,-2128), (32,-32): (-64,-224), (32,32): (-1216,-4256),
    }, {
        (-32,0): (1008,1680), (-32,32): (0,1200), (-8,8): (0,1344),
        (0,8): (480,480), (8,-8): (0,684), (16,0): (360,360),
        (32,-32): (0,144), (256,-256): (0,1200),
    }),
    ((0,128), (0,-128), {
        (-64,0): (11520,11520), (-32,0): (-32256,16128), (-32,32): (34560,34560),
        (-16,-16): (46080,-23040), (-16,0): (23040,-11520), (-4,-4): (-40320,0),
        (-4,0): (8640,0), (0,-32): (-11520,-11520), (0,-2): (2880,-1440),
        (0,8): (57600,-28800), (8,8): (39168,0), (64,-64): (-34560,-34560),
        (64,0): (-34560,-34560),
    }, {
        (-32,-32): (15360,15360), (-32,32): (30464,-21760), (-16,-16): (26880,-26880),
        (-16,0): (-3840,-3840), (-8,-8): (-28800,-28800), (-4,4): (20160,-20160),
        (0,-16): (17920,17920), (0,-8): (-2240,4480), (0,64): (16128,-16128),
        (8,-8): (-13440,9600), (8,0): (-17280,17280), (16,-16): (-17920,35840),
        (64,64): (-16128,16128),
    }),
    ((32,-32), (-128,0), {
        (-32,0): (18432,-18432), (-16,-16): (2304,-2304), (-16,0): (768,-768),
        (0,8): (-1728,1728), (2,2): (-2016,2016), (16,-16): (-2304,2304),
        (16,0): (-1152,1152),
    }, {
        (-32,0): (-10752,0), (-8,8): (-5376,0), (16,-16): (6912,-6912),
        (16,0): (3456,-3456),
    }),
    ((8,0), (0,-4), {
        (-32,0): (-960,-960), (-32,32): (960,-2496), (-8,0): (-240,-240),
        (-8,8): (-840,-840), (0,16): (-480,-480), (0,64): (-480,-480),
        (4,0): (-168,-168), (16,-16): (240,240), (64,0): (480,480),
    }, {
        (-32,-32): (-384,384), (-8,-8): (-960,960), (-8,0): (-480,480),
        (0,64): (960,-960), (64,0): (-768,768),
    }),
    ((2,2), (-2,-2), {
        (-16,-16): (-576,-576), (-16,16): (-504,504), (-8,-8): (-378,378),
        (0,-16): (-288,-288), (0,4): (-819,63), (0,16): (-252,252),
        (4,0): (-441,441),
    }, {
        (-64,0): (1176,-1176), (-32,-32): (756,-756), (-32,0): (0,-1456),
        (-32,32): (0,-1512), (-16,-16): (0,-896), (-16,0): (-252,252),
        (-8,0): (-1134,-756), (-8,8): (294,-294), (0,-32): (252,-252),
        (0,-16): (0,-448), (0,-8): (-756,0), (0,32): (252,-252),
        (0,64): (672,-672), (0,128): (252,-252), (4,4): (-360,-696),
        (8,-8): (-378,378), (8,0): (-360,-696), (32,-32): (-672,672),
        (32,0): (-252,252), (64,0): (0,1512), (128,0): (0,3024),
    }),
    ((0,32), (4,-4), {
        (-64,0): (-1152,1152), (-4,-4): (720,-1584), (0,-32): (-576,576),
        (8,8): (-1440,3168), (32,0): (576,-576),
    }, {
        (-32,32): (2880,2880), (-16,0): (1152,1152), (-8,8): (1152,1152),
    }),
]


# Natural log by the positive atanh series at (x-1)/(x+1).
def ln(x):
    check(1 < x <= 3, "log range")
    t = (x-1)/(x+1)
    s = 2*sum(t**j/j for j in range(1,48,2))
    return s, s+2*t**49/(49*(1-t*t))


def taylor_bounds():
    C = Q(3955521,10**7)
    a, b, d = Q(159334,10**6), Q(51379,10**7), Q(2411,10**7)
    check(6*a+8*b+12*d == 1+Q(4,10**7), "interpolation count")
    r = Q(29,33)
    ll, lu = ln(Q(2))
    c0 = Q(3957,10000)
    check(6*Q(4,25)+8*Q(51,10000)>1, "short proof count")
    check(ln(Q(25,9))[1]/4+Q(4,25)*ln(Q(9,8))[1] < c0*ll,
          "short proof at the stabilizer lines")
    check(Q(49,100)*(c0-Q(3,8))>Q(1,100), "short proof at the face lines")
    check(ln(1+2*r)[1]/4+a*ln(1/r)[1] < C*ll, "six stabilizer lines")
    for alpha,L,v in [(b,97,Q(3,8)),(d,2073,Q(3945875,10**7))]:
        check(0 < L*alpha < 1 and (1-L*alpha)*(C-v)>Q(1,L),
              "grouping the other lines")
    check(C*lu < ln(Q(13154461,10**7))[0], "updated control price")

    # Exhaust the inclusion-exclusion on sets of blocks. A monomial
    # involving exactly the blocks in T appears once if |T| <= m.
    for n in range(1,25):
        for m in range(n+1):
            for h in range(m+1):
                val = sum(comb(n-h,s-h)*sum((-1)**(i-s)*comb(n-s,i-s)
                                            for i in range(s,m+1))
                          for s in range(h,m+1))
                check(val == 1, "coefficient at a subset of size h")

    # Test the actual composed linear map on 4k+1 bits at t = 8.
    def add(p,j,x):
        if j in p:
            p[j] += x
        else:
            p[j] = x

    # A physical path specified by its k letters has a parity rule for
    # its next qubit. Sum each path backwards for a fixed output.
    for k in range(1,4):
        n = 4*k+1
        t = 8
        coeff = (1-t**4,t*(1+t*t)//2,t*(1-t*t)//2)
        for y in product((0,1),repeat=n):
            w = {y[0]:1}
            for j in range(k):
                b = sum(y[1+4*j:5+4*j])
                u = {}
                for p,c in w.items():
                    h = p+b
                    if h in (0,5):
                        add(u,p,c*coeff[0]*(-1)**p)
                    e = 1-(h%2)
                    add(u,e,c*(coeff[1]+coeff[2]*(-1)**(e+h*(h-1)//2)))
                w = u
            check(sum(c*t**j for j,c in w.items())==t**sum(y),
                  "iterated five-output identity")
    print("Symmetric spanning exponent below 0.3955521")


def face_bounds():
    """Check Bevins's identity and two substitutions in Z[z], z^2=z-1."""
    def power(n):
        return [(1,0), (0,1), (-1,1), (-1,0), (0,-1), (1,-1)][n % 6]

    def add(x,y):
        return x[0]+y[0], x[1]+y[1]

    def mul(x,y):
        a,b = x
        c,d = y
        return a*c-b*d, a*d+b*c+b*d

    # Equation (8) in Bevins, arXiv:2610.17500.
    p = {"aaaaa":(-1,-1), "bbbbb":(-1,2), "ccccc":(-2,1),
         "aabba":(0,1), "bbaaa":(0,1), "abbab":(0,-1), "baabb":(0,-1)}
    p.update({w:power(0) for w in "acaca cacaa accac caacc".split()})
    p.update({w:power(-1) for w in "bbccc ccbbc bcbcb cbcbb".split()})

    def evaluate(P,x):
        r = (0,0)
        for w,y in P.items():
            if all(u in (v,"c") for u,v in zip(w,x)):
                r = add(r,y)
        return r

    def tensor_power(P,n):
        check(all(len(w)==n for w in P), "word length")
        for x in product("ab",repeat=n):
            check(evaluate(P,x)==power(x.count("b")), "face identity")

    tensor_power(p,5)
    # Multiply the second expansion by z before merging the common words.
    rot = {}
    for w,y in p.items():
        s = ""
        scalar = power(1)
        for j,u in enumerate(w):
            for _ in range(1+int(j==4)):
                if u != "a":
                    scalar = mul(scalar, power(3))
                u = {"a":"b", "b":"c", "c":"a"}[u]
            s += u
        rot[s] = mul(y,scalar)
    table = {}
    for w in p.keys() | rot.keys():
        if w in p and w in rot:
            check(p[w] == rot[w], "merge equal coefficients")
            table[w+"c"] = p[w]
        elif w in p:
            table[w+"a"] = p[w]
        else:
            table[w+"b"] = rot[w]
    check(len(table)==24, "Bevins Table I")
    tensor_power(table,6)

    def substitution(j):
        return {u: {w[:j]+w[j+1:]:mul(y,power(e)) for w,y in table.items()
                    if w[j]==tag}
                for u,tag,e in [("a","c",0),("b","a",-1),("c","b",4)]}

    def valid(sub,n):
        for x in product("ab",repeat=n):
            a,b,c = [evaluate(sub[t],x) for t in "abc"]
            check(add(a,b)==c, "substitution linear")
            check(add(a,mul(b,power(1)))==power(x.count("b")),
                  "substitution on the face state")

    first, last = substitution(0), substitution(5)
    valid(first,5)
    valid(last,5)
    check([len(last[t]) for t in "abc"]==[6,9,9], "last grouping")
    composed = {}
    for u,A in first.items():
        check(Counter(w[-1] for w in A)==Counter(a=3,b=3,c=2),
              "joint counts")
        C = {}
        for w,y in A.items():
            for t,r in last[w[-1]].items():
                key = w[:-1]+t
                C[key] = add(C.get(key,(0,0)),mul(y,r))
        check(len(C)==63 and all(v!=(0,0) for v in C.values()), "63 branches")
        composed[u] = C
    valid(composed,9)
    lo, hi = ln(Q(2))
    face = Q(37358,10**5)
    check(ln(Q(63,32))[1] < (16*face-5)*lo, "face exponent")

    # The second six-letter identity, Section 19. The coefficients x+y*z
    # include the signs for the literal letter c=a+b.
    new = {}
    for val, words in [
            ((-1,-1), "aaaaaa"), ((0,1), "aaaabb aabbaa"),
            ((1,-2), "aabbbb"), ((-2,1), "abcccc cacccc"),
            ((1,-1), "abbcbc abcbcb babccb bacbbc ccbbcc ccccbb"),
            ((1,0), "acacca accaac caacac cacaca"),
            ((1,1), "bbaaaa"), ((-1,0), "bbaacc bbccaa"),
            ((0,-1), "bcabab bcbaba cbabba cbbaab"), ((-1,2), "ccbbbb")]:
        for w in words.split():
            new[w] = val
    check(len(new)==24, "second identity")
    tensor_power(new,6)
    # D(a)=z^5 B, D(b)=z^4 C, D(c)=A.
    middle = {u: {w[1:]:mul(y,power(e)) for w,y in new.items() if w[0]==tag}
              for u,tag,e in [("a","b",5),("b","c",4),("c","a",0)]}
    valid(middle,5)
    def through(sub,j,x):
        return [sum(x["abc".index(w[j])] for w in sub[u]) for u in "abc"]
    x = [len(last[u]) for u in "abc"]
    for y in [[57,63,69],[441,504,555]]:
        x = through(middle,0,x)
        check(x==y, "middle grouping")
    check(through(first,-1,x)==[3945]*3, "3945 branches")
    check(ln(Q(3945,2048))[1] < (32*Q(".37330655")-11)*lo,
          "second face exponent")
    print("3945 branches for 32 extra face states")

    def interpolate(C,r,a,b,d=0):
        check(6*a+8*b+12*d>1, "sum of orders")
        check(ln(1+2*r)[1]/4+a*ln(1/r)[1] < C*lo, "stabilizer orders")
        for L,f,v in [(91,b,face),(2256,d,Q(39458716,10**8))]:
            if f:
                check(0<L*f<1 and (1-L*f)*(C-v)>Q(1,L), "block sizes")

    interpolate(Q(395554,10**6),Q(29,33),Q(159344,10**6),Q(54934,10**7))
    C = Q(3954738,10**7)
    interpolate(C,Q(349,400),Q(15892559,10**8),Q(547336,10**8),Q(22165,10**8))
    check(C*hi<ln(Q(13153747,10**7))[0], "new control price")
    print("63 branches. Face and symmetric exponents below 0.37358 and 0.3954738")


# Groups for Section 17. Word counts are unscaled. Multiply labels by 16
# and the changes D and E by 16384. A missing direction is (0,0).
GROUPS = [
    ((-32,32), 1636513373, (0,8), 2205220863, {
        (-16,0): (92160,92160), (0,-32): (122880,122880), (0,-16): (73728,73728),
        (8,-8): (40960,40960), (8,0): (46080,46080), (16,-16): (49152,49152),
        (16,0): (24576,24576),
    }, {
        (-256,0): (-491520,-245760), (-64,0): (-122880,-61440), (-32,-32): (49152,-147456),
        (-8,-8): (12288,-36864), (-4,0): (24576,12288), (8,0): (36864,18432),
        (8,8): (73728,36864), (16,0): (24576,-24576), (32,0): (24576,-24576),
        (32,32): (36864,-36864),
    }),
    ((8,-8), 759576990, (64,-64), 713897183, {
        (-32,-32): (-36864,36864), (-32,0): (-122880,122880), (-32,32): (-172032,0),
        (-16,0): (0,73728), (-16,16): (0,147456), (-8,0): (6144,55296),
        (-8,8): (-30720,30720), (-4,-4): (0,184320), (0,-32): (0,36864),
        (0,-4): (-9216,9216), (0,2): (-23040,23040), (0,4): (-15360,15360), (0,8): (0,36864),
        (0,16): (0,73728), (0,32): (-36864,36864), (8,8): (-30720,30720),
        (32,0): (36864,-36864),
    }, {
        (-64,0): (-368640,368640), (-32,-32): (73728,-73728), (-32,0): (-229376,0),
        (-32,32): (24576,24576), (-16,-16): (73728,-73728), (-16,0): (73728,0),
        (-16,16): (-81920,0), (-8,0): (92160,-92160), (-4,4): (92160,-92160),
        (0,-128): (122880,122880), (0,-64): (73728,73728), (0,-16): (36864,-36864),
        (0,8): (36864,0), (0,16): (-40960,0), (4,-4): (-92160,92160), (8,0): (18432,18432),
        (64,0): (-49152,0),
    }),
    ((8,-8), 976693162, (-32,-32), 955733265, {
        (-64,-64): (30720,30720), (-32,-32): (-18432,18432), (-32,0): (61440,-307200),
        (-8,8): (15360,-76800), (0,-32): (-30720,30720), (0,32): (92160,-92160),
        (8,8): (-15360,-15360), (32,0): (-18432,18432),
    }, {
        (-32,0): (-20480,-20480), (-16,0): (-92160,92160), (-16,16): (-36864,36864),
        (-8,8): (61440,0), (-4,-4): (-20480,0), (0,8): (51200,0), (0,16): (-18432,18432),
        (8,-8): (-61440,0), (8,8): (40960,0), (16,-16): (-36864,-36864),
        (16,0): (-18432,-18432), (128,0): (-368640,368640),
    }),
    ((-32,-32), 1185061380, (-4,-4), 1158375679, {
        (-32,-32): (92160,-92160), (-32,0): (20480,-40960), (-16,-16): (20480,-20480),
        (-16,0): (46080,-46080), (-16,16): (30720,-30720), (-8,-8): (92160,-92160),
        (-8,8): (30720,46080), (-4,-4): (-10240,-15360), (-2,2): (-34560,34560),
        (0,8): (25600,38400), (0,16): (15360,-15360), (0,128): (-307200,307200),
        (4,4): (7680,-7680), (8,-8): (-30720,-46080), (8,8): (20480,30720),
        (16,0): (46080,-46080),
    }, {
        (-32,32): (-15360,76800), (-16,0): (15360,-76800), (0,-128): (-92160,-92160),
        (0,-32): (46080,-230400), (0,32): (-15360,15360), (8,-8): (23040,-115200),
        (8,8): (-7680,-7680), (32,0): (15360,-15360), (64,0): (15360,-76800),
    }),
    ((8,-8), 707460943, (-64,-64), 670630687, {
        (-32,-32): (61440,61440), (-16,0): (0,122880), (-16,16): (0,245760),
        (-8,0): (18432,18432), (-8,8): (51200,51200), (-4,0): (-15360,76800),
        (-2,0): (-17920,69120), (0,-32): (0,61440), (0,8): (0,61440), (0,16): (0,122880),
        (0,32): (61440,61440), (4,4): (15360,15360), (32,0): (-61440,-61440),
    }, {
        (-32,-32): (-40960,-40960), (-32,32): (-122880,122880), (-16,-16): (24576,24576),
        (-16,0): (-122880,0), (-16,16): (-122880,122880), (-8,0): (-153600,153600),
        (-4,4): (122880,-122880), (0,-128): (1228800,0), (0,-16): (12288,12288),
        (0,-8): (-61440,0), (0,8): (61440,0), (0,16): (-61440,61440),
        (8,8): (135168,-135168), (32,32): (-147456,0),
    }),
    ((8,-8), 602365734, (-32,32), 571016307, {
        (-128,0): (344064,0), (-32,-32): (86016,-12288), (-16,-16): (49152,0),
        (-16,16): (0,-147456), (-8,0): (12288,-36864), (-4,0): (0,-36864), (0,-8): (12288,0),
        (0,2): (4608,-4608), (0,4): (-15360,-46080), (0,32): (12288,-12288),
        (4,4): (-27648,-46080), (16,-16): (-49152,0), (16,0): (-24576,0),
        (32,0): (-110592,-36864), (32,32): (-98304,0), (64,64): (-36864,36864),
    }, {
        (-64,0): (-73728,-73728), (-64,64): (-122880,-122880), (-32,-32): (-122880,-122880),
        (-32,0): (-16384,-16384), (-32,32): (-73728,-73728), (-16,-16): (-147456,0),
        (-16,0): (-110592,110592), (-8,8): (-73728,0), (-4,4): (-73728,12288),
        (0,-32): (-49152,-49152), (0,-16): (-73728,0), (0,8): (-18432,-18432),
        (2,-2): (-43008,0), (16,0): (12288,12288), (32,32): (49152,0),
        (64,-64): (73728,73728), (64,0): (122880,122880), (64,64): (73728,73728),
    }),
    ((0,32), 2091395357, (-8,0), 1904882232, {
        (-32,-32): (20480,20480), (-32,0): (-40960,-40960), (-2,-2): (20480,20480),
        (0,32): (40960,40960), (64,0): (-20480,-20480),
    }, {
        (0,16): (81920,81920), (16,0): (30720,30720), (16,16): (61440,61440),
    }),
    ((0,64), 798682377, (0,-64), 788481186, {
        (-32,-32): (49152,49152), (-32,0): (-98304,344064), (-16,-16): (245760,-491520),
        (-16,0): (24576,24576), (-16,16): (-122880,172032), (-8,-8): (-184320,184320),
        (0,-4): (64512,-64512), (0,16): (-24576,-24576), (2,0): (15360,-53760),
        (4,4): (92160,-92160), (8,8): (184320,-184320), (32,-32): (-122880,245760),
        (32,32): (122880,-245760),
    }, {
        (-64,-64): (0,-221184), (-32,-32): (0,-49152), (-32,32): (0,147456),
        (0,-16): (-73728,0), (4,4): (0,12288), (8,-8): (0,-73728), (16,-16): (73728,73728),
        (16,0): (0,-49152), (64,-64): (-368640,-368640), (64,0): (0,-147456),
    }),
    ((64,64), 512976656, (-64,64), 516801273, {
        (-64,0): (614400,0), (-32,0): (163840,0), (-32,32): (368640,368640),
        (-16,-16): (-409600,0), (-8,0): (921600,0), (0,-16): (-204800,0), (0,16): (368640,0),
        (8,-8): (307200,0), (32,32): (122880,122880), (64,0): (-368640,-368640),
    }, {
        (-64,64): (0,-1228800), (-32,-32): (-614400,-614400), (-32,32): (-368640,-368640),
        (-16,-16): (0,-737280), (-16,0): (-307200,-307200), (-16,16): (-49152,-49152),
        (-8,8): (0,-368640), (-4,-4): (0,645120), (0,-16): (0,-368640),
        (0,8): (92160,-276480), (0,16): (73728,0), (0,64): (1105920,-737280),
        (2,2): (0,-322560), (8,-8): (49152,0), (8,0): (61440,-61440), (16,0): (61440,61440),
        (32,-32): (614400,614400), (32,32): (-221184,147456), (64,0): (0,1228800),
    }),
    ((32,-32), 1005301426, (4,-4), 1003519201, {
        (-32,-32): (-18432,-18432), (-4,0): (4608,4608), (16,0): (12288,12288),
        (32,0): (18432,18432),
    }, {
        (-16,-16): (36864,0), (-16,0): (36864,0), (0,-16): (18432,0), (0,-8): (18432,0),
    }),
    ((8,8), 1183455814, (64,0), 1110362278, {
        (-8,8): (92160,92160), (-4,-4): (46080,46080), (0,-2): (23040,23040),
        (0,8): (92160,92160), (0,16): (36864,36864), (8,-8): (30720,30720),
        (8,8): (92160,92160), (32,-32): (122880,122880), (32,32): (73728,73728),
    }, {
        (0,-32): (0,-73728), (32,0): (0,73728),
    }),
    ((128,0), 292890135, (0,128), 292880895, {
        (-32,32): (1548288,-1548288), (-16,16): (442368,-442368), (-8,-8): (86016,86016),
        (-8,0): (552960,-552960), (-4,-4): (-921600,645120), (0,-32): (229376,-229376),
        (0,8): (-129024,129024), (0,16): (221184,-221184), (0,32): (573440,-409600),
        (0,64): (4423680,0), (8,8): (-258048,258048), (32,-32): (-4423680,0),
        (32,0): (-573440,409600), (32,32): (1290240,-1290240), (64,-64): (-2580480,1474560),
        (64,0): (-1548288,1548288),
    }, {
        (-32,32): (1105920,368640), (-16,-16): (737280,-737280), (-16,0): (122880,-122880),
        (-4,0): (92160,-92160), (0,-16): (368640,-368640), (0,8): (921600,307200),
        (0,64): (516096,516096), (8,-8): (-110592,110592), (8,0): (-516096,-172032),
        (32,-32): (-516096,-516096), (32,32): (172032,172032), (64,0): (-1105920,-368640),
    }),
    ((8,0), 648279116, (0,-64), 596046685, {
        (-64,64): (131072,-458752), (-32,0): (122880,-122880), (-32,32): (98304,-98304),
        (-16,0): (16384,-57344), (-16,16): (92160,-92160), (-8,0): (30720,-30720),
        (0,16): (61440,-61440), (0,32): (32768,-114688), (0,64): (24576,-86016),
        (4,0): (21504,-21504), (16,16): (30720,-30720), (64,0): (-24576,86016),
    }, {
        (0,-4): (-14336,14336), (0,64): (61440,-122880), (8,-8): (-36864,36864),
        (16,-16): (-24576,24576), (16,0): (-12288,12288), (32,-32): (-61440,122880),
    }),
    ((32,32), 1134235727, (32,-32), 1374355853, {
        (-16,-16): (49152,0), (0,-32): (-98304,0), (16,-16): (-49152,0), (16,0): (-24576,0),
    }, {
        (-32,-32): (-24576,0), (-16,0): (0,-24576), (8,-8): (0,12288), (32,0): (24576,0),
    }),
    ((-64,0), 901625986, (-4,4), 933159461, {
        (-32,0): (-30720,-92160), (-16,-16): (-30720,-92160), (-2,2): (-15360,-46080),
        (0,64): (-337920,-1013760), (16,-16): (30720,92160), (32,32): (-92160,-276480),
        (64,0): (153600,460800),
    }, {
        (-32,32): (-92160,92160), (-16,0): (-76800,168960), (-16,16): (-30720,67584),
        (0,-64): (-153600,337920), (0,-4): (-57600,126720), (0,8): (-46080,46080),
        (4,4): (-38400,84480), (8,8): (-46080,46080), (16,0): (-30720,30720),
        (64,0): (51200,-112640),
    }),
    ((-8,0), 291724487, (0,-128), 292880895, {
        (16,0): (184320,0), (16,16): (368640,0),
    }, {
        (-32,-32): (61440,61440), (-16,-16): (-122880,-122880), (-16,0): (30720,30720),
        (8,-8): (61440,61440), (16,-16): (20480,20480),
    }),
    ((8,0), 619768163, (4,0), 465163775, {
        (-64,64): (0,245760), (-32,0): (55296,55296), (-16,0): (0,30720),
        (-16,16): (0,73728), (-8,0): (13824,13824), (0,16): (27648,27648), (0,32): (0,61440),
        (4,0): (11520,11520),
    }, {
        (-8,8): (-9216,9216), (0,-4): (-16128,16128), (16,0): (-9216,9216),
        (16,16): (-18432,18432),
    }),
    ((8,-8), 141270173, (2,2), 132774399, {
        (-64,-64): (-23040,-58880), (-64,0): (53760,-53760), (-32,-32): (10752,-10752),
        (-32,0): (-46080,-117760), (-32,32): (-32256,-82432), (-16,-16): (0,-14336),
        (-8,-8): (16128,-16128), (-8,0): (-1792,1792), (-8,8): (-11520,-29440),
        (-4,0): (0,-10752), (-4,4): (6272,-6272), (-2,-2): (4032,-4032), (0,-32): (0,17920),
        (0,-8): (0,-3584), (0,32): (10752,-10752), (16,-16): (0,14336), (16,0): (0,7168),
        (32,0): (-10752,10752), (32,32): (0,28672), (64,0): (-17920,17920),
        (64,64): (-32256,32256), (128,0): (-53760,53760),
    }, {
        (-32,-32): (-7168,-7168), (-32,0): (-30720,0), (-32,32): (-21504,21504),
        (-16,0): (-21504,0), (-16,16): (-21504,21504), (-8,0): (-17920,0),
        (-4,-4): (-30720,30720), (0,-8): (-10752,0), (0,-2): (-13440,0),
        (0,4): (-8064,-8064), (0,16): (-10752,10752), (0,64): (-18432,-18432),
        (4,0): (-18816,18816), (8,-8): (-21504,21504), (8,0): (-7680,0),
        (32,32): (-6144,-6144), (64,0): (14336,0),
    }),
    ((0,32), 1255814882, (32,32), 1218958661, {
        (-64,0): (-49152,0), (0,-32): (-24576,0), (32,0): (24576,0),
    }, {
        (-64,0): (122880,122880), (-16,-16): (49152,49152), (16,-16): (-49152,-49152),
    }),
    ((-4,4), 225216218, (-128,0), 274575839, {
        (-64,0): (-18432,18432), (-64,64): (460800,-460800), (-16,0): (92160,-92160),
        (-8,-8): (-9216,9216), (0,-32): (-92160,92160), (0,-4): (69120,-69120),
        (0,8): (138240,-138240), (0,128): (829440,-829440), (16,0): (92160,-92160),
        (64,-64): (-276480,276480),
    }, {
        (16,-16): (-92160,-276480), (16,0): (-46080,-138240),
    }),
    ((0,64), 319094692, (-64,0), 317569524, {
        (-64,0): (0,-147456), (-16,-16): (0,294912), (-8,-8): (184320,-405504),
        (0,-32): (-172032,270336), (0,4): (-43008,0), (0,64): (0,147456),
        (4,4): (-92160,202752), (8,8): (-184320,405504), (32,-32): (122880,-270336),
        (32,32): (0,147456),
    }, {
        (-32,0): (-122880,-172032), (-16,-16): (147456,0), (-16,16): (73728,73728),
        (-8,8): (-73728,-73728), (-2,2): (73728,0), (0,16): (36864,36864),
        (0,64): (1622016,0), (32,32): (442368,0), (64,0): (-737280,0),
        (64,64): (-221184,-221184),
    }),
    ((8,0), 489497348, (0,-4), 464257023, {
        (-32,0): (-30720,-30720), (-8,0): (-7680,-7680), (-8,8): (-26880,-26880),
        (0,16): (-15360,-15360), (0,64): (-15360,-15360), (4,0): (-5376,-5376),
        (16,-16): (7680,7680), (64,0): (15360,15360),
    }, {
        (-32,-32): (-12288,12288), (-8,-8): (-30720,30720), (-8,0): (-15360,15360),
        (0,64): (30720,-30720), (64,0): (-24576,24576),
    }),
    ((0,64), 266750801, (0,4), 264741564, {
        (-128,-128): (92160,92160), (-64,-64): (165888,165888), (-32,-32): (-43008,43008),
        (-32,0): (-24576,-196608), (-32,32): (18432,18432), (-16,0): (-21504,21504),
        (-16,16): (-12288,-98304), (0,16): (-6144,-49152), (0,64): (30720,79872),
        (0,128): (6144,-79872), (32,-32): (43008,-43008), (32,32): (30720,30720),
    }, {
        (-128,-128): (221184,-221184), (-32,-32): (0,24576), (-32,0): (36864,0),
        (-32,32): (-12288,12288), (-8,0): (-12288,0), (0,32): (-36864,0), (8,-8): (64512,0),
        (64,0): (12288,-12288), (128,-128): (-172032,0),
    }),
    ((64,0), 155157295, (-64,64), 153829414, {
        (-32,-32): (614400,614400), (-32,32): (368640,368640), (-16,-16): (409600,0),
        (-16,0): (614400,614400), (-8,8): (-307200,0), (-2,-2): (691200,0),
        (0,-32): (614400,0), (0,-16): (204800,0), (0,-8): (307200,307200), (4,0): (460800,0),
        (8,0): (921600,0), (32,0): (-614400,0), (64,0): (-614400,-614400),
        (128,0): (-614400,0),
    }, {
        (-32,-32): (614400,614400), (-32,32): (614400,122880), (-16,-16): (614400,122880),
        (-16,0): (307200,307200), (0,-16): (307200,307200), (0,-8): (307200,307200),
        (0,16): (0,-73728), (4,0): (230400,230400), (8,0): (153600,153600),
        (32,-32): (-614400,-614400),
    }),
    ((8,-8), 133385506, (4,-4), 128098179, {
        (-32,-32): (9216,9216), (-32,0): (-61440,61440), (-16,-16): (0,12288),
        (0,-8): (0,3072), (0,-4): (-3840,8448), (0,32): (9216,9216), (16,-16): (0,-12288),
        (16,0): (0,-6144), (32,0): (-9216,-9216), (32,32): (0,-24576),
    }, {
        (-64,-64): (-30720,-30720), (-64,0): (-30720,-30720), (-32,-32): (-18432,18432),
        (-16,-16): (-18432,18432), (-16,0): (-18432,0), (-16,16): (-20480,0),
        (-8,-8): (-36864,6144), (-8,0): (-23040,23040), (-4,4): (-23040,23040),
        (-2,-2): (-6912,-6912), (0,-64): (-18432,-18432), (0,-16): (-9216,9216),
        (0,8): (-9216,0), (0,64): (16384,16384), (2,2): (-10752,0), (8,-8): (-14336,0),
        (8,0): (-4608,-4608), (32,-32): (-16384,-16384), (64,64): (30720,30720),
    }),
    ((-32,32), 98907374, (-128,128), 98062799, {
        (-64,64): (-1105920,-1548288), (-32,32): (-663552,-1105920),
        (-16,-16): (-1327104,-884736), (-8,-8): (0,221184), (-8,8): (-1105920,0),
        (0,-32): (-442368,-1327104), (0,64): (516096,-516096), (0,128): (0,1990656),
        (2,2): (193536,-193536), (4,4): (129024,-129024), (8,8): (0,-221184),
        (16,-16): (0,-442368), (16,0): (110592,-110592), (32,-32): (-516096,516096),
        (32,32): (221184,-221184), (64,0): (1105920,1548288), (64,64): (0,221184),
    }, {
        (-64,0): (-1032192,0), (-64,64): (2211840,0), (-32,-32): (442368,0),
        (-32,32): (663552,-663552), (-16,-16): (442368,0), (-16,0): (442368,-442368),
        (-16,16): (-57344,57344), (-8,8): (0,-663552), (0,-64): (221184,-221184),
        (0,-16): (221184,0), (0,-4): (331776,-331776), (0,8): (221184,0),
        (0,16): (-28672,28672), (0,128): (221184,1990656), (4,-4): (-36864,221184),
        (4,4): (442368,0), (8,0): (110592,0), (64,-64): (-663552,-663552),
        (128,0): (-884736,-442368),
    }),
    ((-32,-32), 165642410, (64,0), 162274793, {
        (-256,0): (122880,122880), (-8,8): (-184320,-184320), (0,-32): (368640,368640),
        (8,-8): (184320,184320),
    }, {
        (-32,-32): (-184320,184320), (-16,-16): (61440,-61440), (-16,0): (-276480,276480),
        (0,-16): (30720,-30720), (0,-8): (-138240,138240), (16,0): (-92160,92160),
        (16,16): (-184320,184320), (64,0): (184320,-184320),
    }),
    ((64,64), 112095024, (128,-128), 111137839, {
        (-64,0): (-516096,516096), (-32,-32): (516096,-516096), (-32,0): (-57344,57344),
        (-16,0): (331776,-331776), (-8,-8): (0,-516096), (-8,8): (-552960,552960),
        (0,-8): (258048,-258048), (0,4): (248832,-248832), (0,8): (-460800,460800),
        (0,32): (-172032,172032), (0,64): (1548288,-1548288), (2,-2): (193536,-193536),
        (8,-8): (258048,-258048), (8,8): (-368640,368640), (16,0): (172032,-172032),
        (32,32): (516096,-516096), (64,-64): (-1548288,1548288), (256,0): (-1548288,1548288),
    }, {
        (-64,0): (663552,-1990656), (-16,-16): (-1032192,688128), (-16,0): (430080,430080),
        (-4,0): (-193536,580608), (0,-4): (-193536,580608), (0,8): (215040,215040),
        (8,-8): (-61440,307200), (16,-16): (-172032,516096), (16,0): (-86016,258048),
    }),
    ((-64,0), 114017565, (128,128), 111137839, {
        (-64,0): (-516096,286720), (-32,0): (-172032,172032), (-16,-16): (172032,-172032),
        (-16,16): (172032,-172032), (-8,0): (-430080,430080), (0,-32): (286720,-286720),
        (0,16): (-344064,344064), (16,-16): (172032,-172032), (32,32): (516096,-516096),
        (64,64): (-516096,516096),
    }, {
        (-32,32): (286720,-630784), (-16,0): (430080,-946176), (-16,16): (344064,-344064),
        (0,-32): (1720320,-688128), (0,16): (172032,-172032), (8,-8): (860160,-344064),
        (64,0): (-286720,630784),
    }),
    ((-2,-2), 101134021, (-128,-128), 98062799, {
        (-32,32): (-248832,248832), (-16,16): (165888,-165888), (0,-32): (-82944,82944),
        (0,16): (82944,-82944), (0,64): (-110592,110592), (8,-8): (-41472,41472),
        (32,-32): (110592,-110592), (64,0): (248832,-248832), (128,0): (497664,-497664),
    }, {
        (-32,32): (-82944,82944), (-16,0): (-124416,124416), (0,-32): (-165888,165888),
        (4,0): (-124416,124416), (8,-8): (-82944,82944), (64,0): (82944,-82944),
    }),
    ((64,64), 88825503, (-2,2), 113883477, {
        (-128,128): (193536,-193536), (-64,0): (82944,-82944), (-32,-32): (-82944,82944),
        (-32,0): (9216,-9216), (-16,0): (32256,-32256), (-8,-8): (-41472,41472),
        (0,-64): (-279552,279552), (0,-8): (-41472,41472), (0,4): (24192,-24192),
        (0,32): (27648,-27648), (8,-8): (-41472,41472), (16,0): (-27648,27648),
        (128,0): (193536,-193536),
    }, {
        (-64,0): (64512,-193536), (-32,0): (39936,-119808), (-16,0): (-69120,-69120),
        (0,8): (-34560,-34560), (16,-16): (27648,-82944), (16,0): (13824,-41472),
    }),
    ((0,4), 180846568, (-4,0), 232643363, {
        (-64,-64): (53760,-53760), (0,-32): (10240,-10240), (0,128): (10240,-10240),
        (32,0): (-10240,10240),
    }, {
        (0,-32): (-35840,35840), (0,8): (3840,3840), (16,-16): (23040,23040),
        (16,0): (11520,11520),
    }),
    ((8,0), 182163309, (2,-2), 132774399, {
        (-128,128): (107520,0), (-64,64): (126976,-45056), (-32,0): (58368,-27648),
        (-16,0): (15872,-5632), (-8,0): (14592,-6912), (0,16): (29184,-13824),
        (0,32): (31744,-11264), (0,64): (-3072,18432), (4,0): (12672,-8832),
        (8,0): (2048,-3328), (16,-16): (1536,-9216), (32,0): (8192,-13312),
        (64,0): (3072,-18432),
    }, {
        (16,-16): (-21504,21504), (16,0): (-10752,10752),
    }),
    ((8,0), 241026840, (-4,0), 230706908, {
        (-64,64): (-40960,40960), (-16,0): (-5120,5120), (0,32): (-10240,10240),
        (4,0): (7680,-7680),
    }, {
        (-16,16): (-6144,6144), (0,16): (-3072,3072), (16,-16): (-30720,30720),
        (16,0): (-15360,15360),
    }),
    ((-2,2), 18631850, (-2,0), 24093695, {
        (-32,32): (2880,-2880), (-16,-16): (-18432,18432), (-8,0): (-11520,11520),
        (-8,8): (20160,-20160), (0,-16): (-13824,13824), (0,64): (34560,-34560),
        (8,8): (-8640,8640), (16,-16): (-9216,9216), (16,0): (-4608,4608),
        (32,-32): (-34560,34560), (64,0): (-2880,2880),
    }, {
        (-128,0): (-74880,40320), (-64,0): (-37440,20160), (-32,0): (-13440,13440),
        (-32,32): (-8064,8064), (-8,8): (-6720,6720), (0,-32): (-29952,-89856),
        (0,512): (-311040,311040), (16,-16): (19584,-19584), (16,0): (9792,-9792),
        (64,0): (8064,-8064),
    }),
    ((4,-4), 31292059, (-2,-2), 31381306, {
        (-16,-16): (-13824,13824), (0,-16): (-6912,6912), (128,0): (48384,-48384),
    }, {
        (-16,0): (-6912,-6912), (0,-32): (-20736,-20736), (0,32): (6912,6912),
        (0,64): (18432,18432), (8,-8): (-10368,-10368), (32,-32): (-18432,-18432),
        (32,0): (-6912,-6912),
    }),
    ((256,0), 27457583, (-256,0), 27457583, {
        (-32,0): (0,-5013504), (-32,32): (0,4177920), (-16,-16): (114688,-114688),
        (-16,16): (139264,-139264), (-8,-8): (-12288,-430080), (-8,8): (0,-2506752),
        (0,-16): (57344,-57344), (0,16): (69632,-69632), (8,8): (-69632,69632),
        (32,32): (3272704,-3272704), (64,0): (0,-4177920),
    }, {
        (-32,0): (0,-3440640), (-32,32): (0,4177920), (-16,-16): (-147456,147456),
        (-16,16): (-122880,122880), (-8,-8): (0,368640), (-8,8): (0,-1720320),
        (0,-16): (-73728,73728), (0,16): (-61440,61440), (8,8): (61440,-61440),
        (32,32): (3010560,-3010560), (64,0): (0,-4177920),
    }),
    ((0,4), 18668890, (128,0), 18295816, {
        (-512,0): (-761856,-761856), (-256,0): (-368640,-368640),
        (-128,-128): (-221184,-221184), (-128,128): (737280,-737280),
        (-64,64): (691200,-691200), (-32,-32): (-110592,-110592), (-8,0): (76800,-76800),
        (-8,8): (153600,-153600), (0,-32): (-102400,102400), (0,-8): (21504,21504),
        (0,16): (27648,-27648), (0,64): (55296,55296), (0,512): (0,1105920),
        (8,-8): (32256,32256), (16,0): (92160,-92160), (16,16): (55296,-55296),
        (64,0): (122880,-122880), (128,-128): (-516096,-516096), (256,0): (417792,98304),
    }, {
        (-128,0): (1075200,-1075200), (-16,16): (18432,-239616), (-8,-8): (6144,49152),
        (0,-16): (21504,-21504), (0,-8): (89600,-89600), (0,16): (9216,-119808),
        (0,64): (-460800,-921600), (4,4): (4608,-59904), (16,-16): (-43008,43008),
        (16,0): (-21504,21504), (32,-32): (460800,921600), (32,32): (-92160,-239616),
    }),
    ((0,-256), 23535071, (0,256), 23535071, {
        (-32,32): (0,-294912), (-16,16): (0,-417792), (0,-32): (0,245760),
        (16,-16): (0,122880),
    }, {
        (-32,32): (0,229376), (-16,16): (0,368640), (0,-32): (0,-278528),
        (16,-16): (0,-139264),
    }),
    ((8,0), 33100230, (0,-2), 24117247, {
        (-128,0): (46080,0), (-64,64): (147456,0), (-16,0): (18432,0),
        (-16,16): (41472,-36864), (0,32): (36864,0), (0,64): (27648,0), (4,0): (4224,-8832),
        (8,0): (-3840,0), (16,-16): (-13824,0), (32,0): (-15360,0), (64,0): (-27648,0),
    }, {
        (-32,-32): (-18432,18432), (-16,0): (-9216,9216), (-8,-8): (-27648,27648),
        (-4,0): (-6912,6912), (-4,4): (-13824,13824), (64,0): (16384,-16384),
    }),
    ((4,4), 32984870, (2,0), 24140799, {
        (-32,-32): (0,-32256), (-16,-16): (-16384,16384), (0,-128): (0,-64512),
        (0,-32): (-6144,-16896), (0,-16): (-8192,8192), (8,8): (-7168,7168),
        (32,0): (6144,16896), (64,0): (0,32256),
    }, {
        (-32,32): (-16128,-16128), (-8,8): (-9216,-9216), (0,8): (-9216,-9216),
        (8,8): (-9216,-9216),
    }),
    ((32,32), 26462890, (0,2), 24117247, {
        (-128,128): (0,21504), (-64,-64): (30720,0), (-32,-32): (-28672,-28672),
        (-16,-16): (21504,0), (0,-32): (-43008,0), (0,32): (7168,7168), (16,-16): (-21504,0),
        (16,0): (-11264,4096), (16,16): (3584,3584), (32,-32): (28672,28672),
        (64,-64): (-30720,0),
    }, {
        (-32,32): (-24576,0), (0,64): (0,-21504), (32,-32): (0,21504), (64,0): (24576,0),
    }),
    ((-64,0), 8048298, (0,256), 7845023, {
        (-32,-32): (1105920,-1105920), (-32,0): (737280,0), (-16,-16): (737280,0),
        (-16,16): (73728,-73728), (-8,8): (24576,-24576), (-2,2): (368640,0),
        (0,-32): (-245760,0), (0,8): (368640,0), (0,16): (49152,-49152), (0,64): (8110080,0),
        (16,-16): (-737280,0), (32,32): (2211840,0), (64,0): (-3686400,0),
        (64,64): (73728,-73728),
    }, {
        (-32,-32): (-122880,270336), (-16,-16): (-737280,1622016), (-16,0): (-61440,135168),
        (-8,-8): (921600,-2027520), (-2,-2): (-46080,101376), (0,-32): (0,98304),
        (0,-4): (-46080,101376), (8,-8): (258048,-258048), (8,0): (460800,-1013760),
        (32,32): (-614400,1351680),
    }),
    ((256,0), 7845023, (0,-256), 7845023, {
        (-32,-32): (12533760,0), (-32,32): (2088960,-2088960), (-16,0): (6266880,0),
        (-16,16): (-139264,139264), (-8,-8): (-208896,208896), (0,16): (-139264,0),
        (8,8): (0,-208896), (64,0): (-2088960,2088960),
    }, {
        (-16,0): (-12288,356352), (-8,-8): (0,6266880), (-8,0): (-184320,184320),
        (0,-32): (-294912,16384), (0,-2): (-8704,252416), (0,2): (-7680,222720),
        (0,64): (-6266880,0), (16,-16): (-147456,147456), (16,0): (-4096,143360),
        (32,-32): (-139264,4038656), (32,32): (139264,-4038656), (64,64): (6266880,-6266880),
    }),
]


def span_groups():
    # Count ordered bases and divide by the number of bases per space.
    counts = []
    for d in range(8):
        a = prod(128-2**i for i in range(d))
        b = prod(2**d-2**i for i in range(d))
        quotient,rem = divmod(a,b)
        check(not rem, "subspace count")
        counts.append(quotient)
    check(counts==[1,127,2667,11811,11811,2667,127,1], "Gaussian binomials")

    def decay(s):
        # Upper bound for 2^(-s). Underestimate the exponential denominator.
        x = s*ln(Q(2))[0]
        k = int(x)
        t = x/(k+1)
        a = term = Q(1)
        for i in range(1,20):
            term *= t/i
            a += term
        return Q(int(2**64/a**(k+1))+1,2**64)

    def check_flat(C,alpha,L,r,b):
        # For r^(127 L alpha) one needs a lower bound.
        x = 127*L*alpha*ln(1/r)[1]
        check(0<x<4, "exponent for Taylor test")
        total = term = Q(1)
        for i in range(1,41):
            term *= x/i
            total += term
        upper = total+term/8  # ratio <= 4/41 throughout this tail
        z = sum(N*r**d*decay((C-b)*L*(128-2**d)) for d,N in enumerate(counts))
        check(z*upper<1, "subspace price strictly below threshold")

    for C,a,w,f,t in [
            (Q(".3953141"),Q(".1581516"),Q(".861"),Q(".00638636"),0),
            (Q(".3952347"),Q(".1577916"),Q(".8556"),Q(".0063675"),Q(".0001926"))]:
        check(6*a+8*f+12*t>1, "subspace coverage")
        check(ln(1+2*w)[1]/4+a*ln(1/w)[1] < C*ln(Q(2))[0], "axis coefficients")
        check_flat(C,f,8,Q(".617"),Q(".37358"))
        if t:
            check_flat(C,t,259,Q(".616"),Q(".3945807"))
    check(Q(".3952347")*ln(Q(2))[1] < ln(Q("1.3151567"))[0], "new price")
    print("Grouping by subspaces, symmetric exponent below 0.3952347")


    for C,a,w,f,t in [
            (Q(".3952977"),Q(".1580762"),Q(".85982"),Q(".00644294"),0),
            (Q(".395219"),Q(".15772217"),Q(".8546"),Q(".00642630"),Q(".00018807"))]:
        check(6*a+8*f+12*t>1, "improved subspace coverage")
        check(ln(1+2*w)[1]/4+a*ln(1/w)[1] < C*ln(Q(2))[0], "axis coefficients")
        check_flat(C,f,8,Q(".6163"),Q(".37330655"))
        if t:
            check_flat(C,t,265,Q(".6163"),Q(".3945807"))
    check(Q(".395219")*ln(Q(2))[1] < ln(Q("1.3151424"))[0], "second identity price")
    print("New face identity, symmetric exponent below 0.395219")


def across_copies(revised=False, face=False, grouped=False, planes=False, middle=False):
    q = Q(13151424 if middle else 13151567 if planes else 13153747 if face else 13154461 if revised else 13160741,10**7)
    if not revised:
        check(q**4 > 3, "control bound")
    price = (0,1,q)
    h = branch_cost(25)

    def multiplicities(n):
        data = grouped_words(n, [[comb(n,j)] for j in range(n+1)])
        return {w: row[0] for w,row in data.items()}

    m, n = multiplicities(23), multiplicities(25)
    f = {z: rule32(23,z) for z in m}
    g = {w: rule32(25,w) for w in n}

    def dot(a, b):
        return a[0]*b[0]+a[1]*b[1]

    def residual(z):
        x,y = z
        return {w: 512-x*(u-v)-y*(u+v)-dot(f[z],w)-dot(z,g[w])
                for w in n for u,v in (w,)}

    def control(z):
        return h*price[kind(f[z])]

    R = {z: residual(z) for z in m}
    single = {z: control(z) + sum(n[w] for w in n if R[z][w]) for z in m}
    fixed = branch_cost(48) + branch_cost(23)*sum(n[w]*price[kind(g[w])] for w in n)
    base = fixed + sum(m[z]*single[z] for z in m)
    check(base == 62100497942464676189443 + q*1540529742949037530176,
          "Section 13 before masks")

    if grouped:
        # Leave a residual word outside the group if neither change
        # in the coefficient multiplier involves the word.
        def arm(z, t, dx, dy):
            r = {w: R[z][w] if w in dx or any(dot(w,e) for e in dy.values())
                 else 0 for w in n}
            weight = control(z) + sum(n[w] for w in n if r[w])
            cost = 0
            for w in n:
                a,b = dx.get(w,(0,0))
                v = (r[w]*f[t][0]+a, r[w]*f[t][1]+b)
                cost += n[w]*price[kind(v)]
            return r, weight, h*cost

        used = Counter()
        rounded = []
        for z, i, t, j, dx, dy in GROUPS:
            check(z in m and t in m and z != t and min(i,j)>0, "valid pair")
            check(dx.keys() <= n.keys() and dy.keys() <= n.keys(), "valid changes")
            used[z] += i
            used[t] += j
            r, a, left = arm(z,t,dx,dy)
            s, b, right = arm(t,z,dy,dx)
            words = sum(n[w]*n[v] for w in n for v in n if
                        r[w]*s[v] != dot(dx.get(w,(0,0)),v)+dot(dy.get(v,(0,0)),w))
            joint = control(z)*control(t) + left + right + words
            rate = Q(joint)/(a*b)
            check(0 < rate < 1, "group saving")
            rounded.append(int((1-rate)*min(i*a,j*b)*10**12/3**48))
        check(len(GROUPS) == 44 and len(used) == 46, "group sizes")
        check(sum(used.values()) == 39858604466 and
              all(used[z] <= m[z] for z in used), "enough distinct words")
        check(sum(rounded) == (2158788435 if middle else 2158781101 if planes else 2158669261 if face else 2158267677), "group savings")
        print("Saved in units of 3^48/10^12", sum(rounded))
        ceiling = base - Q(sum(rounded)*3**48,10**12)
        print("T exponent with 44 pairs for display only", log2(ceiling)/192)
        check(ln(ceiling/2**75)[1] < (192*Q(394580520 if middle else 394580523 if planes else 394580563 if face else 394580694,10**9)-75)*ln(Q(2))[0],
              "T exponent with 44 pairs")
        return

    def row(Rz, other_f, D):
        # 16384 times R_z(w) F(z') + D(w) in the units of the paper.
        return {w: (Rz[w]*other_f[0]+32*D[w][0],
                    Rz[w]*other_f[1]+32*D[w][1]) for w in n}

    used = set()
    savings = []
    for z, t, dx, dy in COUPLINGS:
        check(z in m and t in m and z != t and {z,t}.isdisjoint(used),
              "pairs must be disjoint")
        used.update((z,t))
        check(dx.keys() <= n.keys() and dy.keys() <= n.keys(), "pair entries")
        D = {w: dx.get(w,(0,0)) for w in n}
        E = {v: dy.get(v,(0,0)) for v in n}
        X, Y = row(R[z],f[t],D), row(R[t],f[z],E)
        left = sum(n[w]*price[kind(X[w])] for w in n)
        right = sum(n[v]*price[kind(Y[v])] for v in n)
        # Compare coefficients in units of 1/512^2.
        words = sum(n[w]*n[v] for w in n for v in n
                    if R[z][w]*R[t][v] != 32*(dot(D[w],v)+dot(E[v],w)))
        joint = control(z)*control(t) + h*(left+right) + words
        rate = Q(joint) / (single[z]*single[t])
        check(0 < rate < 1, "strict saving for pair")
        savings.append((1-rate)*min(m[z]*single[z],m[t]*single[t]))
    check(len(used) == 28, "all 14 pairs")
    # Round each saving down before the last power test.
    if revised:
        floors = [int(s*10**10/3**48) for s in savings]
        check(sum(floors) == (14567364 if face else 14567174), "new cross-copy saving")
        ceiling = base - Q(sum(floors)*3**48,10**10)
        print("Pair savings in units of 3^48/10^10", floors)
        print("Updated T exponent for display only", log2(ceiling)/192)
        # Use the certified upper exponent appropriate to the control price
        # using the same rational bounds for logs as in Section 15.
        x = ceiling/2**75
        check(ln(x)[1] < (192*Q(39458714 if face else 39458716,10**8)-75)*ln(Q(2))[0],
              "updated exact upper exponent")
        return
    floors = [int(s*10**8/3**48) for s in savings]
    check(sum(floors) == 145649, "total cross-copy saving")
    print("Pair savings in units of 3^48/10^8", floors)
    ceiling = base - Q(sum(floors)*3**48,10**8)
    check(ceiling**1250 < 2**94701, "cross-copy exponent below 0.3945875")
    print("14 disjoint pairs, exponent for display only", log2(ceiling)/192)


if __name__ == "__main__":
    local()
    small_example()
    certificate()
    conjugate_trick()
    grouped()
    paths()
    alternating()
    adaptive()
    masked()
    rotated()
    coupled()
    weighted()
    across_copies()
    taylor_bounds()
    across_copies(True)
    face_bounds()
    across_copies(True, True)
    across_copies(False, False, True)
    across_copies(True, True, True)
    span_groups()
    across_copies(True,True,True,True)
    across_copies(True,True,True,True,True)
    print("PASS")
