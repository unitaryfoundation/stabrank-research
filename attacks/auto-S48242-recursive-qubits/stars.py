"""Exact-rank interpolation with five pairs sharing a switch.
Numerical search proposes positive tilts. Only rational and enclosing
ball computations are used for acceptance.
"""

import math
from fractions import Fraction as Q

from flint import arb as A
from flint import arb_series as S
from flint import ctx
from forty import FACE_RATE, check_forty

ctx.prec = 154
ctx.cap = 3
M = 10**9
N0 = M - 1100
b = A(38685) / 100000
q = (-b * A(2).log()).exp()
p = A(FACE_RATE.numerator) / FACE_RATE.denominator
c = 1 - ((p - b) * A(2).log()).exp()
# (switch target, number of stars per unit). Target zero omits the sixth row.
G = [(0, 6600), (3, 119268685), (4, 832821918), (5, 47902797)]
# (ordinary slots, switch target or zero for no switch, number of rows per unit)
R = [
    (1, 0, 1143589589),
    (2, 0, 253980844),
    (16, 7, 1323152370),
    (16, 15, 1241046876),
    (17, 8, 1436820363),
    (18, 8, 82873743),
    (43, 40, 515324000),
    (47, 43, 899954501),
    (51, 26, 109932708),
    (109, 42, 27211940),
    (110, 94, 416149798),
    (122, 47, 104001902),
    (125, 118, 17789399),
    (241, 227, 85444329),
    (256, 214, 18025),
    (256, 241, 82126502),
    (257, 245, 55573997),
    (432, 412, 40122995),
    (595, 214, 27624152),
    (595, 568, 48646141),
    (1140, 0, 21090531),
    (1238, 0, 24733585),
    (2441, 0, 20386088),
    (2657, 0, 1385993),
    (4938, 0, 10407861),
    (9495, 0, 3968696),
    (10277, 0, 1164103),
    (17202, 0, 484544),
    (18727, 0, 2090216),
    (33927, 0, 781513),
    (34864, 0, 558928),
    (61467, 0, 146881),
    (64214, 0, 597564),
    (121227, 0, 323682),
    (131968, 0, 108680),
    (260274, 0, 94536),
    (278121, 0, 148231),
    (738986, 0, 22845),
    (784771, 0, 112549),
]


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def rat(z):
    return A(z.numerator) / z.denominator


def trial(x):
    """Newton steps for the two tilted means. Return rational trial values."""
    Q0 = float(q)
    y = 1 - x
    V = math.exp(1.2 * (1 - 2 * x) + 0.1)
    U = math.exp(0.3 * (1 - 2 * x))
    for _ in range(7):
        e = f = h = k = l = 0.0
        for j, n in G:
            s0 = s1 = m1 = b1 = m2 = 0.0
            for t in range(2):
                for i in range(6):
                    hit = int(bool(j) and i == (j if t else 1))
                    w = (
                        (V * x if t else y)
                        * math.comb(5, i)
                        * (U * x) ** i
                        * y ** (5 - i)
                    )
                    w *= Q0 ** ((5 - i if t else i) + hit)
                    s0 += w
                    s1 += w * t
                    m1 += w * i
                    b1 += w * i * t
                    m2 += w * i * i
            a = s1 / s0
            z = m1 / s0
            e += n * a / M
            f += n * z / M
            h += n * a * (1 - a) / M
            k += n * (b1 / s0 - z * a) / M
            l += n * (m2 / s0 - z * z) / M
        D = h * l - k * k
        e -= x
        f -= 5 * x
        V *= math.exp(max(-1, min(1, (k * f - l * e) / D)))
        U *= math.exp(max(-0.5, min(0.5, (k * e - h * f) / D)))
    return tuple(A(round(t * 10**12)) / 10**12 for t in (V, U))


def evaluate(x, tup):
    V, U = tup
    y = 1 - x
    a = U * x
    logcost = -x * x.log() - y * y.log() - x * (V.log() + 5 * U.log())
    # For a zero center the i marks cost q^i. For a marked center
    # the 5-i unmarked positions cost q^(5-i).
    s0 = (y + q * a) ** 5
    s1 = (q * y + a) ** 5
    for j, n in G:
        z = y * s0 + V * x * s1
        if j:
            z -= (1 - q) * (
                y * 5 * q * a * y**4
                + V * x * math.comb(5, j) * a**j * (q * y) ** (5 - j)
            )
        logcost += n * z.log() / M
    for k, j, n in R:
        hit = k * x * ((k - 1) * y.log()).exp()
        if j:
            alt = math.comb(k, j) * (j * x.log() + (k - j) * y.log()).exp()
            hit = y * hit + x * alt
        logcost += n * (1 - c * hit).log() / M
    return logcost


def test(l, r, depth=0):
    m = (l + r) / 2
    z = rat(m)
    w = rat((r - l) / 2)
    if w * 5 < z * (1 - z):
        pars = trial(float(m))
        require(all(t > 0 for t in pars), "tilts")
        f = evaluate(S([z, 1]), pars)
        require(f[0] < -z / 10**7, ("midpoint", float(z), float(f[0] / z)))
        try:
            g = evaluate(S([z + A(0, w.upper()), 1]), pars)
        except ValueError:
            g = None
        if g is not None and f[0] + w * (abs(f[1]) + w * abs(g[2])) < -rat(r) / 10**7:
            return 1
    require(depth < 47, "bisection")
    return test(l, m, depth + 1) + test(m, r, depth + 1)


def counts():
    require(
        all(k >= 1 and n > 0 and (j == 0 or 2 <= j <= k) for k, j, n in R), "face rows"
    )
    require(sum(n for k, j, n in R) == 8 * N0, "face count")
    require(A(3) / 4 < q < 1 and 0 < c < 1, "discounts")
    require(all(n > 0 and j in (0, 3, 4, 5) for j, n in G), "star types")
    require(
        sum(n for j, n in G) == M
        and sum(n * (5 + int(bool(j))) for j, n in G) == 6 * N0,
        "Pauli count",
    )
    require(M == 10**9 and N0 + 1000 < M, "interpolation")
    # Stars with target five with all six slots marked are fixed.
    h = A(1) / 1000
    frac = A(sum(n for j, n in G if j == 5)) / M - 6 * h
    require(
        -h * h.log() - (1 - h) * (1 - h).log() + frac * q.log() < -A(3) / 1000,
        "dense tail",
    )


if __name__ == "__main__":
    print("Star groups", len(G), "face rows", len(R), "maximum recursion depth 48")
    check_forty()
    counts()
    print("b", b, "verified intervals", test(Q(1, 10**6), Q(999, 1000)))
