"""Stronger mask bound, with regular face shuffles.

The search for trial points uses floating point. The acceptance tests only use
rational arithmetic and enclosing balls. Each tilt can be chosen independently.
"""

import math
from fractions import Fraction as Q

from face import check_face
from flint import arb as A
from flint import arb_series as S
from flint import ctx

ctx.prec = 152
ctx.cap = 3
M = 10**9
FRACTION_A = 41054
a = A(FRACTION_A) / 100000
d = 1 - a
p = 10 * a
r = 5 - p
eta = A(1100) / M
c6 = 7 * d - 4 - d / 6
c7 = 4 - 6 * d
rho = a * d / (4 - d)
kappa = A(5) / 100
b = A(38984) / 100000
pf = A(37095992412) / 10**11
q = (-b * A(2).log()).exp()
c = 1 - ((pf - b) * A(2).log()).exp()

# (slots, rows per unit, population) with -1 for A, 0 for all, and 1 for B.
R = [
    (19, 2716874540, 0),
    (20, 954238158, 0),
    (46, 5451769, 0),
    (53, 1364669151, 0),
    (120, 157071317, 0),
    (138, 366281007, 0),
    (311, 194832333, 0),
    (614, 61501512, 0),
    (703, 9720277, 0),
    (1056, 40549187, 0),
    (1819, 2073120, 0),
    (2083, 25476549, 0),
    (4108, 6280769, 0),
    (4705, 7027841, 0),
    (9279, 5875006, 0),
    (18297, 2479117, 0),
    (20959, 346147, 0),
    (31499, 51051, 0),
    (36081, 1296833, 0),
    (62116, 305980, 0),
    (71151, 424378, 0),
    (122490, 237320, 0),
    (140307, 172701, 0),
    (276680, 233867, 0),
    (715870, 53066, 0),
    (820000, 85216, 0),
    (1, 4042599, 1),
    (7, 1816743092, 1),
    (22, 255597297, -1),
]


def require(ok, note):
    if not ok:
        raise ArithmeticError(note)


def rat(x):
    return A(x.numerator) / x.denominator


def stream(k, n, j):
    # Shuffle D copies of the indicated population and ignore unused slots.
    units = {-1: FRACTION_A, 0: 100000, 1: 100000 - FRACTION_A}
    size = units[j] * (M // 100000)
    D = (k * n + size - 1) // size
    require((D - 1) * size < k * n <= D * size, "stream capacity")
    return D * size


ROWS = [(k, n, j, stream(k, n, j)) for k, n, j in R]


def face_tilt(w, k, fill):
    y = 1.0
    r = float(c)
    for _ in range(4):
        s = w * y / (1 + (y - 1) * w)
        zero = (1 - s) ** (k - 1)
        hit = r * k * s * zero
        y = (1 - fill * r * (k - 1) * s * (1 - s) ** (k - 2) - (1 - fill) * hit) / (
            1 - fill * r * zero - (1 - fill) * hit
        )
    return y


def trial(x):
    # Damped updates to estimate the worst split and appropriate row tilts.
    # A successful certificate does not require these guesses to be optimal.
    log = math.log
    pa = float(a)
    pb = 1 - pa
    P0 = 10 * pa
    R0 = 5 - P0
    Q0 = float(q)
    t = -0.18 * x * (1 - x)
    V = W = 1 + 0.26 * (1 - 2 * x)
    T = U = 1 + 0.30 * (1 - 7 * x) * (1 - x) ** 5
    for _ in range(25):
        u = x + pb * t
        v = x - pa * t
        w = x + pa * pb * t / (4 - pb)
        P = (1 - u) * (1 - v) + Q0 * (V * u * (1 - v) + W * v * (1 - u)) + V * W * u * v
        B = (1 - v) ** 2 + 2 * Q0 * W * v * (1 - v) + W * W * v * v
        ratio = (1 - v + Q0 * W * v) / (Q0 * (1 - v) + W * v)
        W = (P0 * (1 - u + Q0 * V * u) / P + 2 * R0 * (1 - v + Q0 * W * v) / B) / (
            P0 * (Q0 * (1 - u) + V * u) / P + 2 * R0 * (Q0 * (1 - v) + W * v) / B
        )
        V = ratio
        mb = 1 - v + T * v
        T = (mb**5 - 5 * (1 - Q0) * T * v * (1 - v) ** 4) / (
            mb**5 - (1 - Q0) * (1 - v) ** 5
        )
        num = den = 0.0
        for k, h in [(6, 7 * pb - 4 - pb / 6), (7, 4 - 6 * pb)]:
            norm = 1 - w + U * w
            S = norm**k - k * (1 - Q0) * U * w * (1 - w) ** (k - 1)
            num += (
                k
                * h
                * (norm ** (k - 1) - (k - 1) * (1 - Q0) * U * w * (1 - w) ** (k - 2))
                / S
            )
            den += k * h * (norm ** (k - 1) - (1 - Q0) * (1 - w) ** (k - 1)) / S
        U = num / den
        dt = (
            log(v * (1 - u) / ((1 - v) * u))
            + log(Q0)
            - 10 * log(V / W)
            + log(T / U)
            + 6600 / M / pa * (1 / Q0 - 1)
        )
        for k, n, j, mass in ROWS:
            if j:
                Y = face_tilt(v if j > 0 else u, k, k * n / mass)
                dt += mass / M * log(Y) * (1 / pb if j > 0 else -1 / pa)
        t += 0.42 * dt / (pb / (u * (1 - u)) + pa / (v * (1 - v)))

    def rounded(y):
        return A(round(y * 10**11)) / 10**11

    params = tuple(map(rounded, (t / (x * (1 - x)), V, W, T, U)))
    require(
        abs(params[0]) < 1 and all(q < h < 1 / q for h in params[1:]), "Pauli tilts"
    )
    Y = [
        rounded(
            face_tilt(x + (pb if j < 0 else -pa if j > 0 else 0) * t, k, k * n / mass)
        )
        for k, n, j, mass in ROWS
    ]
    require(all(A(98) / 100 < v < A(102) / 100 for v in Y), "face tilts")
    return params, Y


def evaluate(x, tup):
    (lam, V, W, T, U), odds = tup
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
    for k, N, s, Y in [(6, d / 6, -a, T), (6, c6, rho, U), (7, c7, rho, U)]:
        w = x + s * t
        h = 1 + (Y - 1) * w
        row = h**k - k * (1 - q) * Y * w * (1 - w) ** (k - 1)
        dw = k * (
            (Y - 1) * h ** (k - 1) - (1 - q) * Y * (1 - w) ** (k - 2) * (1 - k * w)
        )
        grad += N * s * (dw / row - k * Y.log())
        value += N * (row.log() - k * w * Y.log())
    for (k, n, j, mass), Y in zip(ROWS, odds, strict=True):
        slope = d if j < 0 else -a if j > 0 else 0
        w = x + slope * t
        h = 1 + (Y - 1) * w
        z = Y * w / h
        f = ((k - 1) * ((1 - w).log() - h.log())).exp()
        cost = 1 - c * k * z * f
        if j:
            deriv = mass * ((Y - 1) / h - Y.log()) + n * c * k * Y * f * (k * z - 1) / (
                h * h * (1 - z) * cost
            )
            grad += slope * deriv / M
        value += (mass * (h.log() - w * Y.log()) + n * cost.log()) / M
    return value + x * (1 - x) * grad**2 / (2 * kappa)


def test(l, r, depth=0):
    m = (l + r) / 2
    z = rat(m)
    w = rat((r - l) / 2)
    pars = trial(float(m))
    f = evaluate(S([z, 1]), pars)
    require(f[0] < -z / 10**7, ("midpoint", float(z), float(f[0] / z)))
    if w * 4 < z * (1 - z):
        g = evaluate(S([z + A(0, w.upper()), 1]), pars)
        if f[0] + w * (abs(f[1]) + w * abs(g[2])) < -rat(r) / 10**7:
            return 1
    require(depth < 47, "bisection")
    return test(l, m, depth + 1) + test(m, r, depth + 1)


def curvature():
    require(all(k >= 1 and n > 0 and j in (-1, 0, 1) for k, n, j in R), "counts")
    require(sum(n for k, n, j in R) == 8 * (M - 1100), "face count")
    require(A(3) / 4 < q < 1 and 0 < c < 1, "discounts")
    require(c6 > 0 and c7 > 0 and a < d and a > 6 * eta and r > 0, "Pauli counts")

    def bound(k):
        return k * (k - 1) * ((1 / q - 1) ** 2 / q + 2 * (1 - q) / q**2)

    up = -2 * a * d * p * (1 - q * q) + 2 * a * a * r * (q**-2 - 1)
    up += a * a * d / 6 * bound(6) + rho * rho * (c6 * bound(6) + c7 * bound(7))
    print("Pauli curvature bound", up)
    require(up < 0, "Pauli curvature")
    for group, share in [(-1, a), (1, d)]:
        loss = 11 * c * sum(k * n for k, n, j in R if j == group) / (10 * (1 - c) * M)
        require((1 - loss / share) * a * a * d > kappa, "split curvature")
    h = A(99) / 100
    require(
        -h * h.log() - (1 - h) * (1 - h).log() + (a - A(1) / 100 - 6 * eta) * q.log()
        < -A(4) / 100,
        "dense",
    )


if __name__ == "__main__":
    print("Row types", len(R), "maximum recursion depth 48")
    check_face()
    require(A(1338942114) / 10**6 < A(2) ** (28 * pf), "face rate")
    curvature()
    print("b", b, "passed", test(Q(1, 10**6), Q(99, 100)))
