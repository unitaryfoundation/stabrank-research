"""Round 29 route 48 (referee of route 35): independent exact arithmetic in K = Q(zeta_8).
Elements are 4-tuples of Fractions (c0,c1,c2,c3) = sum c_j w^j, w^4 = -1.  No code shared with
scripts/r29_35_lib.py or scripts/r26_04_amax.py.  v_pi(x) = v_2(N_{K/Q}(x)).
"""
from fractions import Fraction as Fr

INF = 10 ** 9
ZERO = (Fr(0),) * 4
ONE = (Fr(1), Fr(0), Fr(0), Fr(0))
W = (Fr(0), Fr(1), Fr(0), Fr(0))
I_ = (Fr(0), Fr(0), Fr(1), Fr(0))
IPOW = [ONE, I_, (Fr(-1), Fr(0), Fr(0), Fr(0)), (Fr(0), Fr(0), Fr(-1), Fr(0))]


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def mul(x, y):
    out = [Fr(0)] * 4
    for i, a in enumerate(x):
        if a == 0:
            continue
        for j, b in enumerate(y):
            if b == 0:
                continue
            k = i + j
            if k < 4:
                out[k] += a * b
            else:
                out[k - 4] -= a * b
    return tuple(out)


def gal(x, k):
    """sigma_k : w -> w^k, k odd."""
    out = [Fr(0)] * 4
    for i, a in enumerate(x):
        e = (i * k) % 8
        if e < 4:
            out[e] += a
        else:
            out[e - 4] -= a
    return tuple(out)


def iszero(x):
    return all(a == 0 for a in x)


def norm(x):
    p = x
    for k in (3, 5, 7):
        p = mul(p, gal(x, k))
    assert p[1] == p[2] == p[3] == 0
    return p[0]


def inv(x):
    n = norm(x)
    p = mul(mul(gal(x, 3), gal(x, 5)), gal(x, 7))
    return tuple(a / n for a in p)


def v2(q):
    if q == 0:
        return INF
    a, b = q.numerator, q.denominator
    return ((a & -a).bit_length() - 1) - ((b & -b).bit_length() - 1)


def vpi(x):
    return INF if iszero(x) else v2(norm(x))


def scal(q, x):
    return tuple(q * a for a in x)
