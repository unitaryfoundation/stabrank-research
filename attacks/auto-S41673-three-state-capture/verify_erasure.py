"""Rational interval checks for ERASURE.md, with no third-party imports."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from pathlib import Path

if Path(__file__).with_name("verify_capture.py").is_file():
    from verify_capture import check, log_bounds, power_bounds
else:
    from verify import check, log_bounds, power_bounds


# Round out to limit denominators before evaluating the log and exp series.
SCALE = 10**21


@lru_cache(None)
def power(x, a):
    if x == 0:
        return Q(0), Q(0)
    check(x > 0 and a > 0, "power domain")
    if x < Q(1, 5):
        lo, hi = power(2 * x, a)
        dl, dh = power(Q(2), a)
        return lo / dh, hi / dl
    if x > 5:
        lo, hi = power(x / 2, a)
        dl, dh = power(Q(2), a)
        return lo * dl, hi * dh
    return power_bounds(x, a)


class I:
    def __init__(self, lo, hi=None):
        lo = Q(lo)
        hi = lo if hi is None else Q(hi)
        check(lo <= hi, "interval endpoints")
        self.lo = Q((lo * SCALE) // 1, SCALE)
        self.hi = -Q((-hi * SCALE) // 1, SCALE)

    def __add__(self, y):
        y = interval(y)
        return I(self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, y):
        return self + -interval(y)

    def __rsub__(self, y):
        return -self + y

    def __mul__(self, y):
        y = interval(y)
        v = [a * b for a in (self.lo, self.hi) for b in (y.lo, y.hi)]
        return I(min(v), max(v))

    __rmul__ = __mul__

    def inv(self):
        check(self.lo > 0, "positive denominator")
        return I(1 / self.hi, 1 / self.lo)

    def __truediv__(self, y):
        return self * interval(y).inv()

    def __rtruediv__(self, y):
        return self.inv() * y

    def __pow__(self, a):
        if a == 2:
            return self * self
        a = Q(a)
        return I(power(self.lo, a)[0], power(self.hi, a)[1])

    def __lt__(self, y):
        return self.hi < interval(y).lo

    def __gt__(self, y):
        return self.lo > interval(y).hi


def interval(x):
    return x if isinstance(x, I) else I(x)


p = Q("0.709856472")
nu = 2 * p / (1 + p)
c = I("0.70710678118654752440", "0.70710678118654752441")
F = (1 + c) / 2
t = 2 * c - 1
D = t * t
cut = I(".673")
r = I(".45")


def g(z):
    return ((1 + z) ** nu + (1 - z) ** nu) / 2


def eta(z):
    return (1 - g(z)) / (z * z)


def omega(z):
    return ((1 + z * z) ** (nu / 2) - 1) / (z * z)


def count():
    # Ratios and coefficients are powers of t times powers of i.
    # Each element is (t-exponent, i-exponent).
    letters = [(1, 0), (1, 2), (0, 1), (0, 3), (-1, 0), (-1, 2)]

    def killed(*factors):
        return sum(u for u, _ in factors) == 0 and sum(v for _, v in factors) % 4 == 2

    def pair(x, y):
        m = sum(killed(x, (0, s)) for s in (1, 3))
        ab = sum(
            killed(x, (-1, s)) or killed(y, (1, h))
            for s, h in product((0, 2), repeat=2)
        )
        xx = [
            sum(killed(x, y, (u, v + s)) for s in (0, 2))
            for u, v in [(-1, 1), (0, 0), (1, 1)]
        ]
        return [Q(ab, 4), Q(m, 2)] + [Q(i, 2) for i in xx]

    for x, y in product(letters, repeat=2):
        w = [(a + b) / 2 for a, b in zip(pair(x, y), pair(y, x))]
        for k in (Q(0), Q(1)):
            masses = [8, 8 - 2 * k, k, 2, k]
            check(
                sum(a * b for a, b in zip(w, masses))
                == 4 + (1 - k) * (x[0] == y[0] == 0),
                "erasure count",
            )
    print("36 ordered letter pairs, both endpoints in k")


def basic():
    check(2 * c.lo**2 < 1 < 2 * c.hi**2, "sqrt")
    check(2 * F**3 > 1 and 1 - F < r * r * F * F, "base case and pair coordinate")
    h = t * c / (4 - t * c)
    check(1 - p > h * (1 + p), "odd coefficients")

    def b(z):
        y = c * (1 + z) / 2
        return y / (2 * t - D * y)

    check(
        b(cut) ** p + b(-cut) ** p + 2 * (F + (1 - F) * cut**2) ** p > I("3.0001"),
        "one-site cutoff",
    )
    # The fractions on the two B letters.
    v = F + (1 - F) * D
    check(2 - 2 * (F / v) ** p * g(D * cut) ** (1 + p) < I(".044"), "B intercept")
    check(2 * p * (1 - D) * (F / v) ** p / v < I("1.4"), "B slope")
    # Bound the cost of grouping the two signs.
    s = I(".7")
    j = I(2) ** (1 - p)
    check(s / j + p * (1 / s) ** (1 / p) > 1 + p, "small normalized mean")
    kappa = (I(4) ** (1 - p) - 1) / (s * (1 + 1 / j))
    check(kappa < I(".39"), "grouping error")
    rate = -p * I(log_bounds(F.lo)[0], log_bounds(F.hi)[1]) / I(*log_bounds(Q(2)))
    check(I(".16216436625") < rate < I(".16216436626"), "binary rate")
    print("0.16216436625 < p log2(1/F) < 0.16216436626")


def check_bin(index, k, v, ell, lo, hi):
    k, v, ell, lo, hi = map(I, (k, v, ell, lo, hi))
    # Linearize at Q=F, L=ell. A multiplies the mean G on AB.
    q = 1 + 4 * (F - ell)
    A = 8 * (F * F * v / q) ** p
    M = (8 - 2 * k) * F**p
    w = [1 / D, I(1), D]
    s = [ell + u * (1 - 2 * F + ell) for u in w]
    X, Y, Z = xx = [m * (F * F / d) ** p for d, m in zip(s, (k, I(2), k))]
    dq = p * (-4 * A * v / q + sum(2 * u * a / d for u, a, d in zip(w, xx, s)))
    dl = p * (4 * A * v / q - sum((1 + u) * a / d for u, a, d in zip(w, xx, s)))
    check(dq > I("2.2") and I("-1e-10") < dl < I("1e-10"), "tangent slopes")
    re = X * omega(r / t) / D - Y * eta(r)
    im = Y * omega(r) - X * eta(I(1)) / D - Z * D * eta(t * r)
    check(re > 0 and im > 0, "joint coordinate")
    const = A * (1 + p - p * v) + sum(xx) - 14
    if index == 1:
        u = (D * hi + r) / (1 - hi)
        check(u < 1, "conditional signs")
        loss = A * eta(u) / (1 - hi) ** (2 - nu)
        h = (1 + hi * (1 + D) + r) ** 2 + (1 + D + r) ** 2
        gain = (nu / 2) / h ** (1 - nu / 2)
        check(re > loss, "real pair term")
        check(M * D * omega(t * hi) > A * eta(hi) + loss * D * D, "real site terms")
        check(A * gain > M * D * eta(t), "imaginary site terms")
        check(const + M > I("1.9e-9"), "small bin")
        print("small real parts: margin > 1.9e-9 before L slope")
        return
    check(
        A * omega(I(1)) > M * D * eta(t) * (1 + D * hi * hi) ** (p * nu / 2),
        "imaginary site terms",
    )
    err = I(".39") * 8 / A * (1 / (1 + hi) ** nu + 1 / (1 - hi) ** nu)
    check(err < I("2.15"), "coefficient on B squared")
    for x in (I(0), I(".15")):
        check(
            I("2.15") * (I(".044") + I("1.4") * x) ** 2 < I(".00417") + x,
            "affine error bound",
        )
    for z in (lo, hi):
        margin = const + A * (1 + p) * (g(z) - 1) + M * (1 + D * z * z) ** p
        check(margin > I(".0045"), "secant endpoint")
    print(f"bin {index}: margin > .0045 before grouping error and L slope")


if __name__ == "__main__":
    count()
    basic()
    check_bin(1, "1", "1", ".735231449217105", "0", ".30")
    check_bin(2, "1", "1", ".735231449217105", ".30", ".55")
    check_bin(3, ".8", ".97", ".729121202707601", ".55", ".673")
