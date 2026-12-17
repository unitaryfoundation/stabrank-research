"""One-tilt certificate for the two-switch face rows.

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
b = A(38677) / 10**5
p = A(FACE_RATE.numerator) / FACE_RATE.denominator
q = (-b * A(2).log()).exp()
c = 1 - ((p - b) * A(2).log()).exp()
e = (1 - q) * (1 - A(6600) / M)
# k ordinary slots, two switch coefficients and n rows per unit
R = [
    (1, 0, 0, 34129689),
    (2, 0, 0, 1116533476),
    (3, 0, 0, 46144026),
    (13, 6, 6, 97037737),
    (16, 7, 7, 4135099632),
    (31, 12, 12, 36179752),
    (32, 11, 19, 428611291),
    (48, 6, 6, 143896176),
    (50, 18, 30, 273964556),
    (51, 16, 33, 585104382),
    (58, 27, 29, 134167454),
    (97, 35, 60, 337406675),
    (136, 38, 78, 61393744),
    (160, 41, 117, 112929998),
    (175, 53, 120, 132797122),
    (257, 30, 0, 72404942),
    (432, 180, 0, 142931565),
    (1044, 0, 0, 62316560),
    (2109, 0, 0, 21150370),
    (4422, 0, 0, 15203803),
    (8890, 0, 0, 3776199),
    (17733, 0, 0, 4574761),
    (61467, 0, 0, 1624279),
    (265054, 0, 0, 613011),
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
    require(sum(n for k, left, r, n in R) == 8 * U0, "face count")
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
        require(f[0] < -z / 10**8, ("midpoint", float(z), float(f[0] / z)))
        try:
            g = evaluate(S([z + A(0, w.upper()), 1]), pars)
        except ValueError:
            g = None
        if g is not None and f[0] + w * (abs(f[1]) + w * abs(g[2])) < -rat(r) / 10**8:
            return 1
    require(depth < 47, "bisection")
    return test(left, m, depth + 1) + test(m, r, depth + 1)


if __name__ == "__main__":
    print("Face rows", len(R), "maximum recursion depth 48")
    check_twenty_seven()
    counts()
    print("b", b, "verified intervals", test(Q(1, 10**6), Q(9999, 10000)))
