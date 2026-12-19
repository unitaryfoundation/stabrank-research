"""Four face rows per Pauli star, with two switches drawn from its leaves.

The acceptance test uses rational arithmetic and enclosing balls. Floating
point is used only to suggest positive rational tilts.
"""

import math
from fractions import Fraction as Q

from flint import arb as A
from flint import arb_series as S
from flint import ctx

from twenty_seven import FACE_RATE, check_twenty_seven

ctx.prec = 155
ctx.cap = 3
M = 10**9
U0 = M - 1100
b = A(386745) / 10**6
p = A(FACE_RATE.numerator) / FACE_RATE.denominator
q = (-b * A(2).log()).exp()
c = 1 - ((p - b) * A(2).log()).exp()
e = (1 - q) * (1 - A(6600) / M)
# k ordinary slots, two switch coefficients and n rows per unit
R = [
    (1, 0, 0, 13178155),
    (2, 0, 0, 1174387078),
    (13, 6, 6, 170912366),
    (32, 11, 19, 635097239),
    (48, 6, 6, 22336271),
    (48, 17, 29, 256471995),
    (52, 21, 23, 103365564),
    (53, 17, 34, 381073489),
    (57, 20, 0, 93444453),
    (58, 27, 29, 219514415),
    (100, 36, 62, 201458317),
    (120, 35, 35, 106019843),
    (127, 38, 87, 137126187),
    (169, 44, 123, 111650662),
    (257, 30, 0, 63543839),
    (257, 92, 0, 84934937),
    (432, 180, 0, 87604034),
    (595, 338, 0, 33792357),
    (1009, 0, 0, 53234519),
    (2100, 0, 0, 26294568),
    (4422, 0, 0, 13364885),
    (9095, 0, 0, 4683645),
    (17733, 0, 0, 4296891),
    (64214, 0, 0, 1633903),
    (278121, 0, 0, 571588),
]


def require(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def rat(v):
    return A(v.numerator) / v.denominator


def factors(x, q, e, c):
    """Star with center t. The powers of the two leaf weights are applied separately."""
    y = 1 - x
    out = []
    for t in (0, 1):
        # r of the two sampled leaves are marked
        hit = [math.comb(15, j) * x**j * y ** (15 - j) for j in (1 - t, 8 - t, 15 - t)]
        row = []
        for i in range(6):
            prob = (
                sum(
                    math.comb(i, r) * math.comb(5 - i, 2 - r) * hit[r] for r in range(3)
                )
                / 10
            )
            d = 5 - i if t else i
            row.append(
                math.comb(5, i) * q**d * (1 - e * (d == 1)) * (1 - c * prob) ** 4
            )
        out.append(row)
    return out


def trial(x):
    """Newton iterations for a rational candidate tilt. No claim of convergence."""
    y = 1 - x
    u = 0.33 * (1 - 2 * x)
    table = factors(x, float(q), float(e), float(c))
    for _ in range(7):
        a = math.exp(u) * x
        mean = var = 0.0
        for z, row in zip([y, x], table):
            p = [v * a**i * y ** (5 - i) for i, v in enumerate(row)]
            h = sum(p)
            m = sum(i * v for i, v in enumerate(p)) / h
            mean += z * m
            var += z * (sum(i * i * v for i, v in enumerate(p)) / h - m * m)
        u += (5 * x - mean) / var
    return A(round(10**12 * math.exp(u))) / 10**12


def evaluate(x, V):
    y = 1 - x
    a = V * x
    u = x.log()
    v = y.log()
    Z0, Z1 = [
        sum(z * a**i * y ** (5 - i) for i, z in enumerate(row))
        for row in factors(x, q, e, c)
    ]
    val = y * (Z0.log() - v) + x * (Z1.log() - u - 5 * V.log())
    for k, left, r, n in R:

        def term(j, k=k):
            return math.comb(k, j) * (j * u + (k - j) * v).exp()

        prob = term(1)
        if r or left:
            prob = (
                y * y * prob
                + x * y * (term(1 + left) + term(1 + r))
                + x * x * term(1 + left + r)
            )
        val += n * (1 - c * prob).log() / M
    return val


def counts():
    require(
        M == 10**9
        and M - U0 == 1100
        and M // 10**6 == 1000
        and 5 * M + M - 6600 == 6 * U0,
        "star counts",
    )
    require(0 < q < 1 and 0 < e < 1 and 0 < c < 1, "discounts")
    require(
        all(
            n > 0 and left >= 0 and r >= 0 and k >= 1 + left + r for k, left, r, n in R
        ),
        "face rows",
    )
    require(sum(n for k, left, r, n in R) + 4 * M == 8 * U0, "face count")
    x = A(9999) / 10000
    y = 1 - x
    f = A(sum(n for k, left, r, n in R if (k, left, r) == (13, 6, 6))) / M
    require(-x * x.log() - y * y.log() - f * c * x**15 < -A(2) / 10000, "dense tail")


def test(left, r, depth=0):
    m = (left + r) / 2
    z = rat(m)
    w = rat((r - left) / 2)
    if w * 5 < z * (1 - z):
        pars = trial(float(m))
        require(pars > 0, "tilts")
        f = evaluate(S([z, 1]), pars)
        require(f[0] < -z / 10**9, ("midpoint", float(z), float(f[0] / z)))
        try:
            g = evaluate(S([z + A(0, w.upper()), 1]), pars)
        except ValueError:
            g = None
        if g is not None and f[0] + w * (abs(f[1]) + w * abs(g[2])) < -rat(r) / 10**9:
            return 1
    require(depth < 47, "bisection")
    return test(left, m, depth + 1) + test(m, r, depth + 1)


if __name__ == "__main__":
    print("Additional face row types", len(R), "maximum recursion depth 48")
    check_twenty_seven()
    counts()
    print("b", b, "verified intervals", test(Q(1, 10**6), Q(9999, 10000)))
