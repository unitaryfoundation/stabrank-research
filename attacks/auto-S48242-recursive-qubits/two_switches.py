"""One-tilt certificate for the two-switch face rows.

The acceptance test uses rational arithmetic and enclosing balls. Floating
point is used only to suggest positive rational tilts.
"""

import math
from fractions import Fraction as Q

from flint import arb as A
from flint import arb_series as S
from flint import ctx
from forty import FACE_RATE, check_forty

ctx.prec = 155
ctx.cap = 3
M = 10**9
U0 = M - 1100
b = A(38678) / 10**5
p = A(FACE_RATE.numerator) / FACE_RATE.denominator
q = (-b * A(2).log()).exp()
c = 1 - ((p - b) * A(2).log()).exp()
e = (1 - q) * (1 - A(6600) / M)
# k ordinary slots, two switch coefficients and n rows per unit
R = [
    (1, 0, 0, 5783626),
    (2, 0, 0, 1166723351),
    (13, 6, 6, 105933151),
    (15, 6, 7, 873051785),
    (16, 7, 7, 3243152148),
    (32, 11, 19, 405048384),
    (48, 16, 30, 965063434),
    (52, 21, 23, 98795574),
    (58, 27, 29, 189140672),
    (97, 35, 60, 242826406),
    (120, 35, 35, 91127058),
    (169, 44, 123, 339097284),
    (432, 180, 0, 167253101),
    (1009, 0, 0, 56570563),
    (2109, 0, 0, 24298625),
    (4457, 0, 0, 17812921),
    (17733, 0, 0, 6375224),
    (64214, 0, 0, 1336356),
    (278121, 0, 0, 601537),
]


def require(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def rat(v):
    return A(v.numerator) / v.denominator


def trial(x):
    """Newton steps on the mean number of marked leaves."""
    y = 1 - x
    u = 0.33 * (1 - 2 * x)
    q0 = float(q)
    e0 = float(e)
    for _ in range(7):
        a = math.exp(u) * x
        mean = var = 0.0
        for z, t, j in [(y, q0 * a / (y + q0 * a), 1), (x, a / (q0 * y + a), 4)]:
            d = 5 * e0 * t**j * (1 - t) ** (5 - j)
            mean += z * (5 * t - j * d) / (1 - d)
            var += z * (5 * t * (1 - t) / (1 - d) - d * ((5 * t - j) / (1 - d)) ** 2)
        u += (5 * x - mean) / var
    return A(round(10**12 * math.exp(u))) / 10**12


def evaluate(x, V):
    y = 1 - x
    a = V * x
    u = x.log()
    v = y.log()
    Z0 = (y + q * a) ** 5 - 5 * e * q * a * y**4
    Z1 = (q * y + a) ** 5 - 5 * e * q * y * a**4
    val = y * (Z0.log() - v) + x * (Z1.log() - u - 5 * V.log())
    for k, l, r, n in R:

        def term(j, k=k):
            return math.comb(k, j) * (j * u + (k - j) * v).exp()

        prob = term(1)
        if r or l:
            prob = (
                y * y * prob
                + x * y * (term(1 + l) + term(1 + r))
                + x * x * term(1 + l + r)
            )
        val += n * (1 - c * prob).log() / M
    return val


def counts():
    require(M == 10**9 and M - U0 == 1100 and 5 * M + M - 6600 == 6 * U0, "star counts")
    require(0 < q < 1 and 0 < e < 1 and 0 < c < 1, "discounts")
    require(
        all(n > 0 and l >= 0 and r >= 0 and k >= 1 + l + r for k, l, r, n in R),
        "face rows",
    )
    require(sum(n for k, l, r, n in R) == 8 * U0, "face count")
    x = A(9999) / 10000
    y = 1 - x
    f = A(sum(n for k, l, r, n in R if (k, l, r) == (13, 6, 6))) / M
    require(-x * x.log() - y * y.log() - f * c * x**15 < -A(3) / 10000, "dense tail")


def test(l, r, depth=0):
    m = (l + r) / 2
    z = rat(m)
    w = rat((r - l) / 2)
    if w * 5 < z * (1 - z):
        pars = trial(float(m))
        require(pars > 0, "tilts")
        f = evaluate(S([z, 1]), pars)
        require(f[0] < -z / 10**8, ("midpoint", float(z), float(f[0] / z)))
        try:
            g = evaluate(S([z + A(0, w.upper()), 1]), pars)
        except ValueError:
            g = None
        if g is not None and f[0] + w * (abs(f[1]) + w * abs(g[2])) < -rat(r) / 10**8:
            return 1
    require(depth < 47, "bisection")
    return test(l, m, depth + 1) + test(m, r, depth + 1)


if __name__ == "__main__":
    print("Face rows", len(R), "maximum recursion depth 48")
    check_forty()
    counts()
    print("b", b, "verified intervals", test(Q(1, 10**6), Q(9999, 10000)))
