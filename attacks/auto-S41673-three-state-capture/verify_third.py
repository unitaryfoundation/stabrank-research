"""Interval certificate for the three-site product bound. Needs python-flint 0.9."""

from itertools import permutations, product

from flint import arb, ctx

ctx.prec = 145
p = arb("0.7128")
nu = 2 * p / (1 + p)
c = 1 / arb(2).sqrt()
F = (1 + c) / 2
t = 2 * c - 1
D = t * t
r = arb(".45")


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def G(z):
    return ((1 + z) ** nu + (1 - z) ** nu) / 2


def omega(z):
    return ((1 + z * z) ** (nu / 2) - 1) / (z * z)


def eta(z):
    return (1 - G(z)) / (z * z)


def basic():
    require(arb(2) * F ** (6 * p) > 1 and 1 - F < r * r * F * F, "base, pair amplitude")
    require(1 - p > t * c * (1 + p) / (4 - t * c), "coefficient sign")
    limit = arb(".7")

    def b(z):
        y = c * (1 + z) / 2
        return y / (2 * t - D * y)

    require(
        b(limit) ** p + b(-limit) ** p + 2 * (F + (1 - F) * limit**2) ** p > 3,
        "coarse cutoff",
    )
    # Tangent to p W^(-1/p) at 0.937 and the minimum of the quadratic.
    j = arb(2) ** (1 - p)
    x = arb(".937")
    a = (1 + p) * x ** (-1 / p)
    slope = 1 / j - x ** (-1 / p - 1)
    require(a - slope * slope * j * j / arb("1.12") > 1 + p, "sign grouping")
    rate = -p * F.log() / arb(2).log()
    require(arb(".16283680550") < rate < arb(".16283680551"), "rate")
    print("Base case, sign grouping and rate passed", rate.str(17))


def sharpen(z):
    # Tangents at two allocations of the trace slack.
    R = F + (1 - F) * z * z
    intercept = 2 * R**p - 5
    slopes = []
    for sign, frac in [(1, arb(".31")), (-1, arb(".045"))]:
        y = c * (1 + sign * z) / 2
        x = 1 - t * y
        offset = (1 - R) * frac
        q = x * x + offset
        f = (x * x / q) ** p
        g = (y * y / (1 - q)) ** p
        slope = p * (g / (1 - q) - f / q)
        slopes.append(slope)
        intercept += f + g - slope * offset
    a, b = slopes
    l = (a + b - (a * a + b * b).sqrt()) / 2
    return (
        a > 0
        and b > 0
        and intercept + (1 - R) * l > 0
        and p * (4 - 2 / (F * c)) + (a + b) * D - l / F > 0
    )


def cover(lo, hi, good, depth=0):
    # Integers lo and hi are in units of one millionth.
    box = arb(lo + hi, hi - lo) / 2000000
    if good(box):
        return 1
    if hi - lo <= 1 or depth > 23:
        raise ArithmeticError(f"unresolved on {lo} to {hi}")
    mid = (lo + hi) // 2
    return cover(lo, mid, good, depth + 1) + cover(mid, hi, good, depth + 1)


def counting():
    # A ratio is encoded as t^i times the j-th power of the imaginary unit.
    letters = [(1, 0), (1, 2), (0, 1), (0, 3), (-1, 0), (-1, 2)]

    def zero(*args):
        return sum(x for x, _ in args) == 0 and sum(y for _, y in args) % 4 == 2

    def losses(x, y):
        m = sum(zero(x, (0, s)) for s in (1, 3))
        ab = sum(
            zero(x, (-1, s)) or zero(y, (1, j)) for s, j in product((0, 2), repeat=2)
        )
        other = [
            sum(zero(x, y, (a, b + s)) for s in (0, 2))
            for a, b in [(-1, 1), (0, 0), (1, 1)]
        ]
        return [ab, 2 * m] + [2 * j for j in other]

    for x, y in product(letters, repeat=2):
        vals = [u + v for u, v in zip(losses(x, y), losses(y, x))]
        for W in (2, 8):
            weights = [W, W - 2, 1, 2, 1]
            loss = sum(a * b for a, b in zip(vals, weights))
            require(loss == 4 * W + (8 - W) * (x[0] * y[0] == -1), "word count")
    print("All 36 ordered letter pairs passed")


def direct_norm(W, alpha, beta, A, v, q, X, Y, Z, s, R, base, M):
    # Compute the average norm on each of hhh, hhg, hgg, ggg in arbitrary order.
    # All operators are diagonal after averaging signs. Verify the tangent as
    # a linear form on the entire space of diagonal density matrices.
    for g_count in range(4):
        tot = arb(0)
        for a, b, k in permutations([1] * g_count + [0] * (3 - g_count)):
            ha, hb, hk = 1 - a, 1 - b, 1 - k
            ab = (ha + a / D) * (hb + b * D) * (1 - alpha + alpha * hk / F)
            xx = (ha * hb + a * b / D) * (1 - beta + beta * hk / F)
            yy, zz = ha * hb + a * b, ha * hb + D * a * b
            tot += A * (1 + p - p * v * ab / q) + M + X * (1 + p - p * xx / s[0])
            tot += Y * (1 + p - p * yy / s[1]) + Z * (1 + p - p * zz / s[2])
        value = tot / 6 - (3 * W / 2 + 2)
        residual = value - base - M - R * (1 - arb(g_count) / 3 - F)
        require(abs(residual) < arb("1e-30"), "direct operator coefficients")


def certify(i, lo, hi, W, v, x):
    lo, hi, W, v = map(arb, (lo, hi, W, v))
    x = F if x is None else arb(x)
    ell = F * F + (x - F) / t
    q = 1 + 4 * (x - ell)
    A = W * (F * F * v / q) ** p
    M = (W - 2) * F**p
    w = [1 / D, arb(1), D]
    s = [ell + u * (1 - 2 * x + ell) for u in w]
    X, Y, Z = H = [m * (F * F / d) ** p for m, d in zip([1, 2, 1], s)]
    gq = p * (-4 * A * v / q + sum(2 * u * h / d for u, h, d in zip(w, H, s)))
    gl = p * (4 * A * v / q - sum((1 + u) * h / d for u, h, d in zip(w, H, s)))
    u = -gl / (p * (2 - 1 / F))
    alpha = u * q / (4 * A * v)
    beta = u * s[0] / ((1 + 1 / D) * X)
    R = gq - 2 * p * u
    require(0 < alpha < 1 and 0 < beta < 1 and R > 0, "weights and slope")
    base = (
        A * (1 + p - p * v)
        + sum(H)
        - (3 * W / 2 + 2)
        + gq * (F - x)
        + gl * (F * F - ell)
    )
    direct_norm(W, alpha, beta, A, v, q, X, Y, Z, s, R, base, M)
    re = X * omega(r / t) / D - Y * eta(r)
    im = Y * omega(r) - X * eta(arb(1)) / D - Z * D * eta(t * r)
    require(re > 0 and im > 0, "joint coordinate")
    if i == 1:
        b = (D * hi + r) / (1 - hi)
        require(b < 1, "conditional signs")
        J = A * eta(b) / (1 - hi) ** (2 - nu)
        cap = (1 + hi * (1 + D) + r) ** 2 + (1 + D + r) ** 2
        gain = (nu / 2) * cap ** (nu / 2 - 1)
        require(
            re > J and M * D * omega(t * hi) > A * eta(hi) + J * D * D,
            "small real coordinates",
        )
        require(A * gain > M * D * eta(t), "small imaginary coordinates")
        require(base + M > arb(".00016"), "small margin")
        print("Region 1 margin", (base + M).str(12))
        return
    require(
        A * omega(arb(1)) > M * D * eta(t) * (1 + D * hi * hi) ** (p * nu / 2),
        "imaginary coordinates",
    )
    C = arb(".28") * W * W / (8 * A) * ((1 + hi) ** (-nu) + (1 - hi) ** (-nu))

    def error_box(b):
        # b bounds sqrt(Q-F). Clip only the endpoint of a nonnegative
        # radicand. The upper end suffices throughout this estimate.
        excess = (1 - F) * (1 - lo * lo) - (b * b).lower()
        if excess.upper() < 0:
            return True
        z = (b.upper() + t * excess.upper().sqrt()) ** 2 / (F * (1 - D * hi) ** 2)
        cost = C * (1 - (1 + z) ** (-p)) ** 2
        return cost - R * (b * b).lower() < arb(".00095")

    count = cover(0, 400000, error_box)
    require(1 - F < arb(".4") ** 2, "excess range")
    for z in (lo, hi):
        margin = base + (1 + p) * A * (G(z) - 1) + M * (1 + D * z * z) ** p
        require(margin > arb(".0011"), "large margin")
    print("Region", i, "margin > 0.00015 after grouping over", count, "boxes")


if __name__ == "__main__":
    basic()
    counting()
    print("Sharpened cutoff passed on", cover(590000, 700000, sharpen), "intervals")
    certify(1, "0", ".28", "6.76", ".994", ".85705")
    certify(2, ".28", ".466", "6.90", ".9942", ".85727")
    certify(3, ".466", ".59", "8", ".974", None)
