"""Extra face multipliers from random signed differences of star bits.

The acceptance test uses rational arithmetic and enclosing balls. Floating
point is used only to suggest positive rational tilts.
"""

import math
from fractions import Fraction as Q
from flint import arb as A, arb_series as S, ctx
from twenty_seven import FACE_RATE, check_twenty_seven

ctx.prec = 155
ctx.cap = 3
M = 10**9
U0 = M - 1100
b = A(386723) / 10**6
p = A(FACE_RATE.numerator) / FACE_RATE.denominator
q = (-b * A(2).log()).exp()
c = 1 - ((p - b) * A(2).log()).exp()
e = (1 - q) * (1 - A(6600) / M)
# k ordinary slots, two switch coefficients and n rows per unit
R = [
    (1, 0, 0, 3599898),
    (2, 0, 0, 1166781217),
    (3, 0, 0, 5438858),
    (22, 10, 10, 95221481),
    (24, 9, 14, 83183390),
    (26, 11, 13, 298884375),
    (48, 17, 29, 948071289),
    (53, 17, 34, 233103833),
    (65, 25, 33, 52199747),
    (85, 26, 55, 49311829),
    (100, 36, 62, 128557075),
    (127, 38, 87, 288890150),
    (214, 64, 120, 19487214),
    (257, 30, 0, 91258763),
    (313, 40, 270, 27706008),
    (537, 152, 348, 24985931),
    (703, 199, 499, 30865940),
    (827, 112, 113, 24693286),
    (1500, 422, 1073, 36533817),
    (3149, 0, 0, 18065480),
    (7364, 0, 0, 10279847),
    (23177, 0, 0, 3752657),
    (60255, 0, 0, 1245832),
    (278121, 0, 0, 615879),
]
# Each row uses k signed differences and j independent bits.
WALKS = [
    (150, 2, 357257404),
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


def moments(k, d):
    """Walk probabilities at 0 and 1 and their slopes, conditioning on the
    number of nonzero steps. No floating point enters the acceptance test.
    """
    a0 = a1 = b0 = b1 = d * 0
    y = 1 - d
    z = y**k
    for j in range(k + 1):
        p = z * math.comb(j, j // 2)
        t = p * (j - k * d) / (d * y)
        if j % 2:
            a1 += p
            b1 += t
        else:
            a0 += p
            b0 += t
        z = z * (k - j) * d / ((j + 1) * 2 * y)
    return a0, a1, b0, b1


def suggestion(k, d, x):
    # The trapezoid rule with more than k+1 points is exact before
    # floating point rounding.
    b = 2 * x * (1 - x)
    n = k + 2
    a = h = 0.0
    for t in range(n // 2 + 1):
        z = math.cos(t * math.tau / n)
        p = 1 - d * (1 - z)
        w = (b + (1 - b) * z) * p ** (k - 1) * (1 if t == 0 or 2 * t == n else 2)
        a += p * w
        h += k * (z - 1) * w
    return a / n, h / n


def trial(x):
    """Suggest weights for the slots and a reference density in (0,1)."""
    y = 1 - x
    d = float(c)
    V = 0.33 * (1 - 2 * x)
    w = 0.0
    # Draw five leaves and sixty ordinary slots per star.
    g = 0.0
    for it in range(15):
        a = math.exp(V) * x
        p = x * math.exp(w) / (1 + x * math.expm1(w))
        table = factors(p, float(q), float(e), d)
        mean = var = extra = de = 0.0
        for t, wt in enumerate((y, x)):
            r = [
                v * a**i * y ** (5 - i) * math.exp(g * (5 - i if t else i))
                for i, v in enumerate(table[t])
            ]
            h = sum(r)
            m = sum(i * v for i, v in enumerate(r)) / h
            mean += wt * m
            de += wt * (5 - m if t else m) / 5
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
                    val *= a**i * y ** (5 - i) * math.exp(g * d0)
                    shift = 0.0
                    for index, j0 in enumerate(edges):
                        j = 1 - t + 7 * index
                        z = math.comb(15, j) * p**j * (1 - p) ** (15 - j)
                        shift += j0 * (j - 15 * p) * d * z / (1 - d * z)
                        val *= (1 - d * z) ** j0
                    extra += wt * val / h * shift / 4
        V += (5 * x - mean) / var
        w += (x - p + extra / 15) / (p * (1 - p))
        g = 0.0
        for k, j, n in WALKS:
            prob, slope = suggestion(k, de, x)
            g -= n * d * slope / (5 * M * (1 - d * prob))
    vals = [V, w, math.log(de)]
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
                z = f * math.exp(
                    math.log(math.comb(k, j))
                    + j * math.log(p)
                    + (k - j) * math.log1p(-p)
                )
                s += z
                u += (j - k * p) * z
            b += (x - p + (n / (M * D)) * d * u / (1 - d * s)) / (p * (1 - p))
        vals.append(b)
    return [A(round(10**13 * math.exp(h))) / 10**13 for h in vals]


def evaluate(x, weights):
    V, T, D, *W = weights
    y = 1 - x
    a = V * x
    u = x.log()
    v = y.log()
    h = y + T * x
    value = der = 0
    for k, j, n in WALKS:
        a0, a1, b0, b1 = moments(k, D)
        t = 2 * x * y
        pk = t * a0 + (1 - t) * a1
        value += n * (1 - c * pk).log() / M
        der -= n * c * (t * b0 + (1 - t) * b1) / (M * (1 - c * pk))
    # The slope of C at the trial density D sets the star weight S.
    S0 = (der / 5).exp()
    mass = []
    mean = 0
    # Exponential weight per disagreement in an independent star.
    for t, row in enumerate(factors(T * x / h, q, e, c)):
        z = [
            f * a**i * y ** (5 - i) * S0 ** (5 - i if t else i)
            for i, f in enumerate(row)
        ]
        mass.append(sum(z))
        mean += (
            (x if t else y)
            * sum(w * (5 - i if t else i) for i, w in enumerate(z))
            / (5 * mass[-1])
        )
    Z0, Z1 = mass
    val = (
        y * (Z0.log() - v)
        + x * (Z1.log() - u - 5 * V.log())
        + 60 * (h.log() - x * T.log())
    )
    # Remaining scalar G after the relative entropy estimate.
    val += value - der * D + (1 + (mean - D) ** 2 / (D * (1 - D))).log() / 2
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
    require(
        sum(n for k, left, r, n in R) + sum(n for k, j, n in WALKS) + 4 * M == 8 * U0,
        "face count",
    )
    require(
        all(0 <= M * copies(k, n) - k * n < M for k, left, r, n in R), "integer padding"
    )
    require(WALKS == [(150, 2, 357257404)], "walk sizes")
    require(5 * c * sum(k * n for k, j, n in WALKS) < 4 * M * (1 - c), "walk curvature")
    x = A(9999) / 10000
    y = 1 - x
    f = A(sum(n for k, left, r, n in R if (k, left, r) == (24, 9, 14))) / M
    require(-x * x.log() - y * y.log() - f * c * x**26 < -A(5) / 100000, "dense tail")


def test(left, r, depth=0):
    m = (left + r) / 2
    z = rat(m)
    w = rat((r - left) / 2)
    if w * 5 < z * (1 - z):
        pars = trial(float(m))
        require(
            len(pars) == 3 + len(R) and pars[2] < 1 and all(t > 0 for t in pars),
            "tilts",
        )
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
