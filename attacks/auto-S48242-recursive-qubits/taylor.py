"""Second check using a quadratic Taylor enclosure, independent formula for the slope."""

from fractions import Fraction as Q

from flint import arb as A
from flint import arb_series as S
from flint import ctx
from verify import ROWS as R
from verify import trial

ctx.prec = 152
ctx.cap = 3
M = 10**7
b = A(38987) / 10**5
pf = A(37095992412) / 10**11
a = A(41035) / 100000
d = 1 - a
p = 10 * a
r = 5 - p
e = A(11) / M
q = (-b * A(2).log()).exp()
c = 1 - ((pf - b) * A(2).log()).exp()
g6 = 7 * d - 4
g7 = 4 - 6 * d
kappa = A(9) / 100


def check(x, y):
    if not x:
        raise ValueError(y)


def rat(x):
    return A(x.numerator) / x.denominator


def H(x):
    return -x * x.log() - (1 - x) * (1 - x).log()


def evaluate(x, tup):
    L, V, W, U = tup
    t = L * x * (1 - x)
    u = x + d * t
    v = x - a * t
    D = 1 - q * (V + W) + V * W
    E = 1 - 2 * q * W + W * W
    P = 1 + (q * V - 1) * u + (q * W - 1) * v + D * u * v
    B = 1 + 2 * (q * W - 1) * v + E * v * v

    def sh(k):
        return (1 - x + U * x) ** k - (1 - q) * k * U * x * (1 - x) ** (k - 1)

    z = (
        a * H(u)
        + d * H(v)
        + p * P.log()
        + r * B.log()
        + g6 * sh(6).log()
        + g7 * sh(7).log()
    )
    z += (
        a * u * q.log()
        + 6 * e * (1 / q - 1) * u
        - p * u * V.log()
        - 10 * d * v * W.log()
        - 4 * x * U.log()
    )
    zz = a * d * (
        (v * (1 - u) / (u * (1 - v))).log() + q.log() - 10 * (V / W).log()
    ) + 6 * e * d * (1 / q - 1)
    zz += (
        p * (d * (q * V - 1 + D * v) - a * (q * W - 1 + D * u)) / P
        - 2 * a * r * (q * W - 1 + E * v) / B
    )
    y = (1 - x).log()
    for k, h, flag in R:
        if flag:
            B0 = 1 - c * k * v * (1 - v) ** (k - 1)
            zz += h * a * c * k * (1 - v) ** (k - 2) * (1 - k * v) / (M * B0)
        else:
            B0 = 1 - c * k * x * ((k - 1) * y).exp()
        z += h * B0.log() / M
    return z + x * (1 - x) * zz**2 / (2 * kappa)


def test(l, r, dp=0):
    m = (l + r) / 2
    z = rat(m)
    w = rat((r - l) / 2)
    pars = trial(float(m))
    f = evaluate(S([z, 1]), pars)
    check(f[0] < -z / 10**7, ("midpoint", m))
    if w * 4 < z * (1 - z):
        g = evaluate(S([z + A(0, w.upper()), 1]), pars)
        if f[0] + w * (abs(f[1]) + w * abs(g[2])) < -rat(r) / 10**7:
            return 1
    check(dp < 48, "depth")
    return test(l, m, dp + 1) + test(m, r, dp + 1)


if __name__ == "__main__":
    print("Using series of length three and 30 row types.")
    print(
        "Second-order check passed. Number of certified intervals",
        test(Q(1, 10**6), Q(99, 100)),
    )
