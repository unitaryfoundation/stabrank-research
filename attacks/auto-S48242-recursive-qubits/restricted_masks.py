"""Certificate for the face rows with restricted populations.

The search for trial points uses floating point. The acceptance tests only use
rational arithmetic and enclosing balls. Each tilt can be chosen independently.
"""

import math
from fractions import Fraction as Q

from bernstein import losses
from flint import arb as A
from flint import arb_series as S
from flint import ctx
from forty import FACE_RATE, check_forty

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
kappa = A(1) / 25
b = A(387594) / 1000000
pf = A(FACE_RATE.numerator) / FACE_RATE.denominator
q = (-b * A(2).log()).exp()
c = 1 - ((pf - b) * A(2).log()).exp()

# (number of ordinary slots, target with the switch on or 0 without a switch,
# population -1 for A, 0 for the full mask or 1 for B, row count per unit)
R = [
    (2, 0, 1, 520483787),
    (12, 9, 1, 1333435240),
    (13, 10, 1, 1479303994),
    (14, 8, 1, 331895430),
    (18, 8, -1, 762306760),
    (19, 0, -1, 161634705),
    (19, 9, -1, 64702800),
    (19, 14, -1, 596562296),
    (35, 29, 1, 356830160),
    (36, 30, 1, 876851150),
    (48, 17, -1, 103797059),
    (49, 39, -1, 112805200),
    (50, 19, -1, 48775322),
    (50, 40, -1, 31651482),
    (73, 28, 0, 23005024),
    (75, 63, 0, 18292617),
    (77, 65, 0, 243527336),
    (84, 71, 0, 251073462),
    (119, 21, 0, 71851048),
    (134, 114, 0, 121960190),
    (141, 120, 0, 6447),
    (142, 121, 0, 78405898),
    (243, 207, 0, 209335144),
    (486, 0, 0, 27251878),
    (530, 0, 0, 82807230),
    (1137, 0, 0, 48266076),
    (1238, 0, 0, 1055443),
    (2441, 0, 0, 22101615),
    (4814, 0, 0, 4106195),
    (5241, 0, 0, 6136298),
    (9495, 0, 0, 948631),
    (10336, 0, 0, 3856322),
    (18727, 0, 0, 974184),
    (20386, 0, 0, 1410108),
    (36933, 0, 0, 1184061),
    (66913, 0, 0, 642082),
    (123287, 0, 0, 339826),
    (146624, 0, 0, 62545),
    (260274, 0, 0, 78318),
    (283336, 0, 0, 148883),
    (720896, 0, 0, 9228),
    (784771, 0, 0, 119726),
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
    # h=-1,0,1 selects A, all bits, B for ordinary slots.
    fd = []
    for k, j, h, n in R:
        if j or h:
            jump = {0: 0.0, 1: -pa, -1: pb}[h]
            jk = math.comb(k, j) if j else 0
            fd.append((k, j, jk, jump, float(c), n / M))

    def grad(u, v):
        g = 0
        for k, j, jk, s, cc, tau in fd:
            y = x if s == 0 else (u if s > 0 else v)
            none = 1 - y
            H = k * y * none ** (k - 1)
            p0 = (1 - k * y) * k * none ** (k - 2) if s else 0.0
            if j:
                K = jk * y**j * none ** (k - j)
                p1 = K * (j - k * y) / (y * none) if s else 0.0
                prob = H + u * (K - H)
                ch = (p0 + u * (p1 - p0)) * s + pb * (K - H)
            else:
                prob = H
                ch = s * p0
            g -= tau * cc * ch / (1 - cc * prob)
        return g

    for _ in range(23):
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
        dt += grad(u, v) / (pa * pb)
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
    for k, j, z, n in R:
        l = {0: 0, 1: -a, -1: d}[z]
        y = {0: x, 1: v, -1: u}[z]
        yc = 1 - y
        h = k * y * ((k - 1) * yc.log()).exp()
        change = l * h * (1 - k * y) / (y * yc) if z else 0
        hit = h
        if j:
            z2 = math.comb(k, j) * (j * y.log() + (k - j) * yc.log()).exp()
            if z:
                second = l * z2 * (j - k * y) / (y * yc)
                change = change + u * (second - change)
            change += d * (z2 - h)
            hit += u * (z2 - h)
        cost = 1 - c * hit
        grad -= n * c * change / (M * cost)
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
        all(k >= 1 and n > 0 and (j == 0 or 2 <= j <= k) for k, j, h, n in R), "counts"
    )
    require(sum(n for k, j, h, n in R) == 8 * (M - 1100), "face count")
    require(A(3) / 4 < q < 1 and 0 < c < 1, "discounts")
    require(c6 > 0 and c7 > 0 and a < d and a > 6 * eta and r > 0, "Pauli counts")
    up = -2 * a * d * p * (1 - q * q) + 2 * a * a * r * (q**-2 - 1)
    require(70 * c < 1 - c and all(h in (0, -1, 1) for k, j, h, n in R), "mixed")
    aa = Q(FRACTION_A, 100000)
    dd = 1 - aa
    require(FRACTION_A == 36000 and M == 10**9, "sizes")
    require(
        10 * aa + 2 * (5 - 10 * aa) == 10 * dd
        and (7 * dd - 4) + (4 - 6 * dd) == dd
        and 6 * (7 * dd - 4) + 7 * (4 - 6 * dd) == 4,
        "slot totals",
    )
    spent = losses(R, aa, M)
    loss = max(spent)
    require(loss < Q(81, 100), "entropy losses")
    print(
        "Entropy fractions, rounded up to millionths",
        [math.ceil(x * 10**6) for x in spent],
    )
    require(up < 0 and 4 * a * a * d * d * (1 - rat(loss)) > kappa, "split curvature")
    h = A(99) / 100
    require(
        -h * h.log() - (1 - h) * (1 - h).log() + (a - A(1) / 100 - 6 * eta) * q.log()
        < -A(3) / 100,
        "dense",
    )


if __name__ == "__main__":
    print("Row types", len(R), "maximum recursion depth 48")
    check_forty()
    curvature()
    print("b", b, "passed", test(Q(1, 10**6), Q(99, 100)))
