"""Exact finite checks for COLLISION.md. No external packages."""
from fractions import Fraction as Q
from itertools import product
from math import comb

# Coefficients of 1, zeta, zeta^2, zeta^3 in Z[zeta], zeta^4 = -1.
ONE = (1, 0, 0, 0)
ZERO = (0, 0, 0, 0)


def plus(a, b):
    return tuple(x + y for x, y in zip(a, b))


def times(a, n):
    return tuple(x * n for x in a)


def power(e):
    return tuple((1 if e % 8 < 4 else -1) * int(e % 4 == j) for j in range(4))


def conjugate(a):
    x, y, z, w = a
    return x, -w, -z, -y


def mul(a, b):
    z = [0] * 4
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            z[(i + j) % 4] += x * y * (1 if i + j < 4 else -1)
    return tuple(z)


def square_abs(a):
    return mul(a, conjugate(a))


def nonnegative(a):
    # Real subring x + y sqrt(2).
    x, y, z, w = a
    assert z == 0 and y == -w
    return (x >= 0 and (y >= 0 or x*x >= 2*y*y)) or (y > 0 and x*x <= 2*y*y)


def total(seq):
    a = ZERO
    for b in seq:
        a = plus(a, b)
    return a


def parity(x):
    return x.bit_count() % 2


def walsh(f):
    w = f.copy()
    h = 1
    while h < len(w):
        for i in range(len(w)):
            if i & h == 0:
                u, v = w[i], w[i + h]
                w[i] = plus(u, v)
                w[i + h] = plus(u, times(v, -1))
        h *= 2
    return w


def check(phases):
    n = len(phases)
    f = [power(e) for e in phases]
    # p here is n^2 times the probability in the note.
    p = [square_abs(v) for v in walsh(f)]
    assert total(p) == times(ONE, n*n)
    z = total(mul(x, x) for x in p)
    t = walsh(p)
    assert total(square_abs(v) for v in t) == times(z, n)
    for u in range(n):
        assert t[u] == times(total(mul(f[h ^ u], conjugate(f[h])) for h in range(n)), n)
    # Place error mass 1/8 at each of two shifts. Check good mass exactly.
    for u in range(n):
        v = (u + 1) % n
        ds = [plus(p[i ^ u], p[i ^ v]) for i in range(n)]
        assert nonnegative(plus(times(z, 2), times(total(mul(x, d)
                                                        for x, d in zip(p, ds)), -1)))
        good = [x for x, d in zip(p, ds)
                if x != ZERO and nonnegative(plus(times(x, 8), times(d, -3)))]
        assert nonnegative(plus(times(total(mul(x, x) for x in good), 4), times(z, -1)))
    return z


def columns(r, width):
    for cols in product(range(1 << r), repeat=width):
        yield [sum(parity(h & a) for a in cols) for h in range(1 << r)]


def codes():
    count = 0
    for k in range(1, 6):
        for r in range(1, k + 1):
            for add in columns(r, k - r):
                base = [3*(h.bit_count() + a) for h, a in enumerate(add)]
                for p, b in [(0, 0), (2, 0), (6, 4)]:
                    check([e + p*parity(h) + b*((h & 3) == 3) for h, e in enumerate(base)])
                count += 1
    print("systematic generators through length 5:", count, "with 3 phases each")



def sign_average():
    # Z has an extra normalization 2^(4r) after applying walsh twice in the norm.
    cases = 0
    from itertools import combinations_with_replacement
    for r, limit in [(1, 5), (2, 5), (3, 4)]:
        n = 1 << r
        for p in range(limit+1):
            for cols in combinations_with_replacement(range(1, n), p):
                ll = Q(0)
                lo = Q(0)
                hi = Q(0)
                for u in range(n):
                    active = [v for v in cols if parity(u & v)]
                    ll += Q(1, 1 << len(active))
                    for w in range(n):
                        ww = [v for v in active if parity(v & w)]
                        val = 0
                        for v in ww:
                            val ^= v
                        lo += Q(not ww, n)
                        hi += Q(val == 0, n)
                assert ll <= lo <= hi
                assert ll / n == Q(3, 4)**p * sum(
                    Q(1, 3**mask.bit_count()) for mask in range(1 << p)
                    if all(sum(parity(u & v) for i, v in enumerate(cols) if mask >> i & 1) % 2 == 0
                           for u in range(n)))
                vals = []
                for signs in product((-1, 1), repeat=p):
                    f = [power(sum(s*parity(h & v) for s, v in zip(signs, cols))) for h in range(n)]
                    vals.append(total(mul(z, z) for z in map(square_abs, walsh(f))))
                assert total(vals) == times(ONE, lo*n**3*len(vals))
                assert all(nonnegative(plus(times(ONE, hi*n**3), times(v, -1))) for v in vals)
                cases += 1
    print("sign averages and rank bounds:", cases, "lists including repeats")

def paired():
    num = 0
    for r in range(1, 5):
        for m in range(3):
            enumerator = [0]*(r + 2*m + 1)
            for add in columns(r, m):
                # Cancel 6 times the paired weight and 2 times the systematic weight.
                phase = []
                for h, a in enumerate(add):
                    w = h.bit_count() + 2*a
                    phase.append(3*w - 6*a - 2*h.bit_count())
                    if h:
                        enumerator[w] += 1
                assert check(phase) == times(ONE, 12**r)
                num += 1
            want = [0]*len(enumerator)
            for i in range(1, r+1):
                for j in range(m+1):
                    want[i + 2*j] += comb(r, i)*comb(m, j)*2**((r-1)*m)
            assert want == enumerator
    print("paired matrices:", num, "including averaged weight enumerators")


def point(i, j):
    return Q(2*i*j, i*i+j*j), Q(j*j-i*i, i*i+j*j)


def bounds():
    x, X = point(45, 142)
    u, U = point(31, 65)
    b, B = point(89, 294)
    lam = 2*(1-U)/(u+U)
    assert lam == Q(1922, 3647)
    q = Q(693992271, 10**9)
    assert q**3647 * 2**1922 > 1
    assert ((1+q*q)/2)**908 * 2**393 < 1
    assert (1+q)**935 < 2**711 and Q(3, 2)**665 > 2**389
    rho = Q(8317, 50000)
    slack = (1-rho)/2 * Q(393, 908) - rho*Q(711, 935) - 2*(1-x*u-X*U)/(u+U)
    assert slack > 0 and 2*Q(389, 665) > Q(11699, 10000)

    def rate(t):
        return ((1-b)*rho*t/2 - 2*(1-x*b-X*B))/(3*(1+b))

    assert rate(Q(389, 665)) > Q(450248, 10**8)
    assert rate(Q(1, 2)) < Q(382768, 10**8)
    print("swap slack:", slack)
    print("effective lower, subcode ceiling at fixed directions:", rate(Q(389, 665)), rate(Q(1, 2)))


if __name__ == "__main__":
    bounds()
    codes()
    sign_average()
    paired()
    print("all finite collision checks passed")
