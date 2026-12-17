"""Certificate for the signed face rows.

The search for trial points uses floating point. The acceptance tests only use
rational arithmetic and enclosing balls. Each tilt can be chosen independently.
"""

import math
from fractions import Fraction as Q

from flint import arb as A
from flint import arb_series as S
from flint import ctx
from pressure import pressure

ctx.prec = 152
ctx.cap = 3
M = 10**9
FRACTION_A = 36000
a = A(FRACTION_A) / 100000
d = 1 - a
p = 10 * a
r = 5 - p
eta = A(1100) / M
c6 = 7 * d - 4
c7 = 4 - 6 * d
kappa = A(1) / 5
b = A(387640) / 1000000
pf = A(36754700000) / 10**11
q = (-b * A(2).log()).exp()
c = 1 - ((pf - b) * A(2).log()).exp()

# (ordinary slots, target when the switch is one or 0 for no switch, rows per unit)
R = [
    (2, 0, 497641700),
    (12, 9, 1397994559),
    (14, 7, 690791957),
    (15, 7, 508159559),
    (15, 11, 422813171),
    (16, 12, 1679907198),
    (33, 27, 316225379),
    (38, 31, 536380240),
    (41, 34, 727355041),
    (53, 21, 10690049),
    (65, 25, 88671528),
    (80, 68, 309090189),
    (105, 88, 173401886),
    (119, 21, 67329307),
    (119, 102, 123706141),
    (230, 196, 242237111),
    (485, 0, 73505686),
    (548, 0, 41124708),
    (1009, 0, 7731574),
    (1140, 0, 42449169),
    (2373, 0, 20465663),
    (2681, 0, 1970867),
    (4938, 0, 10193129),
    (9095, 0, 1980116),
    (10277, 0, 3044339),
    (16752, 0, 107450),
    (18929, 0, 2260958),
    (30855, 0, 236177),
    (34864, 0, 970916),
    (56830, 0, 513438),
    (72557, 0, 249076),
    (118272, 0, 401029),
    (246141, 0, 184362),
    (278121, 0, 69401),
    (738986, 0, 121912),
    (835000, 0, 16215),
]


def require(ok, note):
    if not ok:
        raise ArithmeticError(note)


def rat(x):
    return A(x.numerator) / x.denominator


def trial(x):
    # Float arithmetic proposes a split and three tilts. The proof below
    # checks fixed rational numbers, so these need not be optimal.
    log = math.log
    pa = float(a)
    pb = 1 - pa
    P0 = 10 * pa
    R0 = 5 - P0
    Q0 = float(q)
    t = -0.18 * x * (1 - x)
    V = W = 1 + 0.26 * (1 - 2 * x)
    U = 1 + 0.30 * (1 - 7 * x) * (1 - x) ** 5
    for _ in range(9):
        num = den = 0.0
        for k, h in [(6, 7 * pb - 4), (7, 4 - 6 * pb)]:
            norm = 1 - x + U * x
            S = norm**k - k * (1 - Q0) * U * x * (1 - x) ** (k - 1)
            num += (
                k
                * h
                * (norm ** (k - 1) - (k - 1) * (1 - Q0) * U * x * (1 - x) ** (k - 2))
                / S
            )
            den += k * h * (norm ** (k - 1) - (1 - Q0) * (1 - x) ** (k - 1)) / S
        U = num / den
    # Each triple (k,j,n) uses n*ell rows. For j>0 the switch is an A bit.
    fd = []
    for k, j, n in R:
        if j:
            h = k * x * (1 - x) ** (k - 1)
            l = math.exp(log(math.comb(k, j)) + j * log(x) + (k - j) * math.log1p(-x))
            fd.append((float(c) * h, float(c) * (h - l), n / M))
    for _ in range(32):
        u = x + pb * t
        v = x - pa * t
        P = (1 - u) * (1 - v) + Q0 * (V * u * (1 - v) + W * v * (1 - u)) + V * W * u * v
        B = (1 - v) ** 2 + 2 * Q0 * W * v * (1 - v) + W * W * v * v
        ratio = (1 - v + Q0 * W * v) / (Q0 * (1 - v) + W * v)
        W = (P0 * (1 - u + Q0 * V * u) / P + 2 * R0 * (1 - v + Q0 * W * v) / B) / (
            P0 * (Q0 * (1 - u) + V * u) / P + 2 * R0 * (Q0 * (1 - v) + W * v) / B
        )
        V = ratio
        dt = (
            log(v * (1 - u) / ((1 - v) * u))
            + log(Q0)
            - 10 * log(V / W)
            + 6600 / M / pa * (1 / Q0 - 1)
        )
        dt += (
            sum(count * change / (1 - h0 + u * change) for h0, change, count in fd) / pa
        )
        t += 0.42 * dt / (pb / (u * (1 - u)) + pa / (v * (1 - v)))

    def rounded(y):
        return A(round(y * 10**11)) / 10**11

    params = tuple(map(rounded, (t / (x * (1 - x)), V, W, U)))
    require(abs(params[0]) < 1 and all(q < h < 1 / q for h in params[1:]), "tilts")
    return params


def evaluate(x, tup):
    lam, V, W, U = tup
    t = lam * x * (1 - x)
    u = x + d * t
    v = x - a * t
    D = 1 - q * (V + W) + V * W
    E = 1 - 2 * q * W + W * W
    P = 1 + (q * V - 1) * u + (q * W - 1) * v + D * u * v
    B = 1 + 2 * (q * W - 1) * v + E * v * v

    def H(s):
        return -s * s.log() - (1 - s) * (1 - s).log()

    # L and its partial derivative in t, at fixed x and fixed tilts.
    value = a * H(u) + d * H(v) + p * P.log() + r * B.log()
    value += (
        a * u * q.log()
        + 6 * eta * (1 / q - 1) * u
        - p * u * V.log()
        - 10 * d * v * W.log()
    )
    grad = a * d * (
        (v * (1 - u) / (u * (1 - v))).log() + q.log() - 10 * (V / W).log()
    ) + 6 * eta * d * (1 / q - 1)
    grad += (
        p * (d * (q * V - 1 + D * v) - a * (q * W - 1 + D * u)) / P
        - 2 * a * r * (q * W - 1 + E * v) / B
    )
    for k, N in [(6, c6), (7, c7)]:
        row = (1 - x + U * x) ** k - k * (1 - q) * U * x * (1 - x) ** (k - 1)
        value += N * (row.log() - k * x * U.log())
    z = (1 - x).log()
    for k, j, n in R:
        h = k * x * ((k - 1) * z).exp()
        cost = 1 - c * h
        if j:
            bnj = math.comb(k, j) * (j * x.log() + (k - j) * z).exp()
            cost += c * u * (h - bnj)
            grad += n * d * c * (h - bnj) / (M * cost)
        value += n * cost.log() / M
    return value + x * (1 - x) * grad**2 / (2 * kappa)


def test(l, r, depth=0):
    m = (l + r) / 2
    z = rat(m)
    w = rat((r - l) / 2)
    pars = trial(float(m))
    f = evaluate(S([z, 1]), pars)
    require(f[0] < -z / 10**7, ("midpoint", float(z), float(f[0] / z)))
    if w * 4 < z * (1 - z):
        # An interval too wide to certify positivity must be bisected.
        try:
            g = evaluate(S([z + A(0, w.upper()), 1]), pars)
        except ValueError:
            g = None
        if g is not None and f[0] + w * (abs(f[1]) + w * abs(g[2])) < -rat(r) / 10**7:
            return 1
    require(depth < 47, "bisection")
    return test(l, m, depth + 1) + test(m, r, depth + 1)


def curvature():
    require(
        all(k >= 1 and n > 0 and (j == 0 or 2 <= j <= k) for k, j, n in R), "counts"
    )
    require(sum(n for k, j, n in R) == 8 * (M - 1100), "face count")
    require(A(3) / 4 < q < 1 and 0 < c < 1, "discounts")
    require(FRACTION_A == 36000 and M == 10**9, "sizes")
    aa = Q(FRACTION_A, 100000)
    dd = 1 - aa
    require(
        10 * aa + 2 * (5 - 10 * aa) == 10 * dd
        and (7 * dd - 4) + (4 - 6 * dd) == dd
        and 6 * (7 * dd - 4) + 7 * (4 - 6 * dd) == 4,
        "slot totals",
    )
    require(c6 > 0 and c7 > 0 and a < d and a > 6 * eta and r > 0, "Pauli counts")
    up = -2 * a * d * p * (1 - q * q) + 2 * a * a * r * (q**-2 - 1)
    require(up < 0 and 4 * a * a * d * d > kappa, "split curvature")
    h = A(99) / 100
    require(
        -h * h.log() - (1 - h) * (1 - h).log() + (a - A(1) / 100 - 6 * eta) * q.log()
        < -A(3) / 100,
        "dense",
    )


if __name__ == "__main__":
    print("Row types", len(R), "maximum recursion depth 48")
    pressure()
    require(
        (
            (A(21).log() * 13 + 2 * A(3).log() + (A(101056) / 10**5).log() / 2)
            / A(2).log()
        )
        / 164
        < pf,
        "face rate",
    )
    curvature()
    print("b", b, "passed", test(Q(1, 10**6), Q(99, 100)))
