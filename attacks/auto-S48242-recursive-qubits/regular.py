"""Fixed counts of ordinary slots and four face rows per Pauli star.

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
b = A(386727) / 10**6
p = A(FACE_RATE.numerator) / FACE_RATE.denominator
q = (-b * A(2).log()).exp()
c = 1 - ((p - b) * A(2).log()).exp()
e = (1 - q) * (1 - A(6600) / M)
# k ordinary slots, two switch coefficients and n rows per unit
R = [
    (1, 0, 0, 12712768),
    (2, 0, 0, 1180803958),
    (13, 6, 6, 166744562),
    (32, 11, 19, 652057000),
    (48, 6, 6, 16919897),
    (48, 17, 29, 250842696),
    (52, 21, 23, 99559948),
    (53, 17, 34, 364548125),
    (57, 20, 0, 99147727),
    (58, 27, 29, 233085960),
    (100, 36, 62, 192243674),
    (120, 35, 35, 97323918),
    (127, 38, 87, 156139851),
    (169, 44, 123, 105719911),
    (257, 30, 0, 60721484),
    (257, 92, 0, 86609040),
    (432, 180, 0, 88387001),
    (595, 338, 0, 32782809),
    (1009, 0, 0, 53088282),
    (2100, 0, 0, 26149295),
    (4422, 0, 0, 13268403),
    (9095, 0, 0, 4679162),
    (17733, 0, 0, 4261875),
    (64214, 0, 0, 1626016),
    (278121, 0, 0, 567838),
]


def require(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def rat(v):
    return A(v.numerator) / v.denominator


def factors(x, q, e, c):
    """Weights by center and total leaf count. Triangle on leaves 1-3 and edge 45."""
    y = 1 - x
    out = []
    for t in (0, 1):
        h = [
            1 - c * math.comb(15, j) * x**j * y ** (15 - j)
            for j in (1 - t, 8 - t, 15 - t)
        ]
        row = [0] * 6
        for a in range(4):
            for r in range(3):
                i = a + r
                d = 5 - i if t else i
                g = math.comb(3, a) * math.comb(2, r) * q**d * (1 - e * (d == 1))
                row[i] += (
                    g
                    * h[r]
                    * h[0] ** math.comb(3 - a, 2)
                    * h[1] ** (a * (3 - a))
                    * h[2] ** math.comb(a, 2)
                )
        out.append(row)
    return out


def copies(k, n):
    """Copies per mask bit, rounding unused slots upward."""
    return (n * k + M - 1) // M


def trial(x):
    """Suggest three kinds of positive rational weights. Every choice is valid."""
    y = 1 - x
    d = float(c)
    V = 0.33 * (1 - 2 * x)
    w = 0.0
    # Draw five leaves and sixty ordinary slots per star.
    for it in range(7):
        a = math.exp(V) * x
        p = x * math.exp(w) / (1 + x * math.expm1(w))
        table = factors(p, float(q), float(e), d)
        mean = var = extra = 0.0
        for t, wt in enumerate((y, x)):
            r = [v * a**i * y ** (5 - i) for i, v in enumerate(table[t])]
            h = sum(r)
            m = sum(i * v for i, v in enumerate(r)) / h
            mean += wt * m
            var += wt * (sum(i * i * v for i, v in enumerate(r)) / h - m * m)
            for a0 in range(4):
                for r0 in range(3):
                    i = a0 + r0
                    edges = [math.comb(3 - a0, 2), a0 * (3 - a0), math.comb(a0, 2)]
                    edges[r0] += 1
                    d0 = 5 - i if t else i
                    val = (
                        math.comb(3, a0)
                        * math.comb(2, r0)
                        * float(q) ** d0
                        * (1 - float(e) * (d0 == 1))
                    )
                    val *= a**i * y ** (5 - i)
                    shift = 0.0
                    for index, j0 in enumerate(edges):
                        j = 1 - t + 7 * index
                        z = math.comb(15, j) * p**j * (1 - p) ** (15 - j)
                        shift += j0 * (j - 15 * p) * d * z / (1 - d * z)
                        val *= (1 - d * z) ** j0
                    extra += wt * val / h * shift / 4
        V += (5 * x - mean) / var
        w += (x - p + extra / 15) / (p * (1 - p))
    vals = [V, w]
    for k, left, r, n in R:
        # The two switch slots use independent sampling with replacement.
        D = copies(k, n)
        b = 0.0
        for _ in range(3):
            p = x * math.exp(b) / (1 + x * math.expm1(b))
            s = u = 0.0
            for j, f in (
                (1, y * y),
                (left + 1, x * y),
                (r + 1, x * y),
                (left + r + 1, x * x),
            ):
                z = f * math.comb(k, j) * p**j * (1 - p) ** (k - j)
                s += z
                u += (j - k * p) * z
            b += (x - p + (n / (M * D)) * d * u / (1 - d * s)) / (p * (1 - p))
        vals.append(b)
    return [A(round(10**13 * math.exp(h))) / 10**13 for h in vals]


def evaluate(x, weights):
    V, T, *W = weights
    y = 1 - x
    a = V * x
    u = x.log()
    v = y.log()
    h = y + T * x
    Z0, Z1 = [
        sum(z * a**i * y ** (5 - i) for i, z in enumerate(row))
        for row in factors(T * x / h, q, e, c)
    ]
    val = (
        y * (Z0.log() - v)
        + x * (Z1.log() - u - 5 * V.log())
        + 60 * (h.log() - x * T.log())
    )
    for (k, left, r, n), F in zip(R, W):
        g = (1 + (F - 1) * x).log()
        lt = F.log()

        def term(j, k=k, lt=lt, g=g):
            return math.comb(k, j) * (j * (u + lt) + (k - j) * v - k * g).exp()

        p = term(1)
        if r or left:
            p = (
                y * y * p
                + x * y * (term(1 + left) + term(1 + r))
                + x * x * term(1 + left + r)
            )
        val += copies(k, n) * (g - x * lt) + n * (1 - c * p).log() / M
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
    require(
        all(0 <= M * copies(k, n) - k * n < M for k, left, r, n in R), "integer padding"
    )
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
        require(len(pars) == 2 + len(R) and all(t > 0 for t in pars), "tilts")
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
