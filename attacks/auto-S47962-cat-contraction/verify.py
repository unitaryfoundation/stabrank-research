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
    print("PASS")
