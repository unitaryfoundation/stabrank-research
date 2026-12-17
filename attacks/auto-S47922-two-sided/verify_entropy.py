"""Outward-rounded checks for ENTROPY.md. Requires python-flint."""

import json
from fractions import Fraction as Q
from math import comb
from pathlib import Path

import verify_tilts as base
from flint import arb as A
from flint import arb_poly as Poly
from flint import ctx

old, prior = base.old, base.prior
require = old.require
ctx.prec = 256
FILE = Path(__file__).with_name("entropy.json")
X = old.circle_pair(493, 1710)
RHO = Q(161730835, 10**9)
L = 8
LN2 = A(2).log()
ONE, ZERO = A(1), A(0)
DL, DR = 25, 24
VARIANCE = A(8)
UNIT = 10**9
DA, DS, DT = A(54) / 1000, A(64) / 1000, A(96) / 1000
STEPS = [A(13 * i) / 320 for i in range(1, L + 1)]
INC = STEPS[0]
SMALL = [A(i) / 56 for i in (3, 6, 9, 17)]
T = Poly([0, 1])


def rat(x):
    return A(x.numerator) / x.denominator


def dec(v):
    return [A(x) / UNIT for x in v]


def ln(x):
    require(x > 0, "logarithm")
    return x.log()


def nlog(x):
    return x * ln(x)


def high(x):
    return x.upper()


def mx(xs):
    return max(high(x) for x in xs)


def dot(xs, ys):
    return sum((x * y for x, y in zip(xs, ys, strict=True)), ZERO)


def inc(xs):
    return [a - b for a, b in zip(xs, [ZERO] + xs[:-1])]


def revsum(xs):
    return [sum(xs[i:], ZERO) for i in range(len(xs))]


def tr(m):
    return list(map(list, zip(*m, strict=True)))


def polymax(f, g, l, r, n):
    """Upper bound f/g by ratios of Bernstein coefficients on [l,r]."""
    require(l < r and f.degree() <= n and g.degree() <= n, "ratio data")
    z = Poly([l, r - l])

    def convert(p):
        q = p(z)
        return Poly([q[n - i] for i in range(n + 1)])(1 + T)

    x, y = convert(f), convert(g)
    require(all(y[i] > 0 for i in range(n + 1)), "positive denominator")
    return mx(x[i] / y[i] for i in range(n + 1))


def charge(angles, alpha):
    require(
        len(angles) == len(alpha) + 1 and all(0 < i < j for i, j in angles),
        "directions",
    )
    x, y = map(rat, X)
    u, v = map(rat, old.circle_pair(*angles[0]))
    W = 2 * (u + v)
    lam = 4 * (1 - v) / W
    require(0 < lam < 1, "lambda")
    s, p = ONE, ZERO
    g = []
    for i, t in zip(angles[1:], alpha, strict=True):
        a, b = map(rat, old.circle_pair(*i))
        step = (t - p) * W / (2 * (a + b))
        u, v, s, p = u + step * a, v + step * b, s + step, t
        g.append(4 * LN2 * (s - (u * u + v * v).sqrt()) / W)
    d = 4 * (s - u * x - v * y) / W
    require(all(0 < z < d * LN2 for z in g), "gain")
    return (
        (-lam * LN2).exp(),
        g,
        ((DL + DR) * 29 - DL * DR - (128 * (DL + DR) - 2 * DL * DR) * (rat(RHO) + d))
        * LN2
        / (DL * DR),
    )


def terms(prof, D, q):
    return [
        sum((row[b] * q ** (w - b) for w, row in prof.items() if w and row[b]), ZERO)
        for b in range(D + 1)
    ]


def exterior(data, profs, endpoints, j=None, sgn=0, limit=None):
    """Independent covers with tilts for the four box constraints."""
    angles, params, layers = data
    q, g, target = charge(angles, SMALL)
    w1, w2, *p = dec(params)
    ell = [ZERO, ZERO]
    offset = ZERO
    if j is not None:
        require(0 <= j < 4 and sgn in (-1, 1) and p[0] > 0, "tilt")
        if j < 2:
            ell[j] = sgn * p[0]
            offset = -ell[j] * limit
        else:
            s, a = limit
            b, r = sgn * p[0], p[1].exp()
            ell[3 - j] = a * (b.exp() - 1) / r
            offset = a * (-b * s + p[1] - 1 + 1 / r)
    val = ZERO
    for D, w, v, lam, prof in zip((DL, DR), (w1, w2), layers, ell, profs, strict=True):
        a, b = ONE, ONE
        for z, u, r in zip(dec(v), SMALL, g, strict=True):
            require(0 <= z < 1, "probability")
            a = (
                -u * ln((1 - z) * (-ln(a) / u).exp() + z * ((128 - D) * r / u).exp())
            ).exp()
            b *= (-u * ln(1 - z)).exp()
        F = Poly(terms(prof, D, q))(w.exp())
        val += ln(a * (D * lam).exp() + b * F) / D
    for h in endpoints:
        cost = val + h * offset - (1 - h) * (w1 + w2) + nlog(h) + nlog(1 - h)
        require(cost < target, ("outside", j, sgn, cost - target))


def priors(P, Q0, mu, nu, zz):
    """Coefficients of the cumulative indicators in the two prefix tests."""
    X0, Y0 = revsum(P), revsum(Q0)
    U, T0 = [ZERO] * L, [ZERO] * L
    J, G = [[ZERO] * L for _ in range(L)], [[ZERO] * L for _ in range(L)]
    K = ZERO

    def diff(w):
        return inc(list(reversed(w)))[::-1]

    b, c = diff(mu), diff(nu)
    require(
        len(P) == len(Q0) == len(b) == len(c) == L
        and mu[0] < 1
        and nu[0] < 1
        and all(v > 0 for v in b + c + P + Q0),
        "prior data",
    )
    for i in range(L):
        a0, d0 = 1 - X0[i], 1 - Y0[i]
        e0 = 1 - X0[i] - Y0[i] + zz * mu[i] * nu[i]
        r = e0 / (a0 * d0)
        K -= INC * (ln(r) + ln(a0) / DL + ln(d0) / DR)
        u = [r] + [(1 - zz * b[j] * nu[i] / P[j]) / d0 for j in range(i, L)]
        t = [r] + [(1 - zz * c[j] * mu[i] / Q0[j]) / a0 for j in range(i, L)]
        table = [t] + [
            [u[j - i + 1]] + [zz * b[j] * c[l] / (P[j] * Q0[l]) for l in range(i, L)]
            for j in range(i, L)
        ]
        for j in range(i, L):
            u1 = j - i + 1
            U[j] += INC * ln(u[u1] / u[u1 - 1])
            T0[j] += INC * ln(t[u1] / t[u1 - 1])
            for l in range(i, L):
                v = l - i + 1
                a, d = table[u1][v], table[u1 - 1][v - 1]
                m, n = table[u1][v - 1], table[u1 - 1][v]
                G[j][l] += INC * (a + d - m - n)
                J[j][l] += INC * ln((a * d) / (m * n))
    return K, J, G, U, T0


def posterior(D, g, P, X0, U, field, k):
    """Probabilities of the labels on a zero block with k zero neighbors."""
    v = ZERO
    tot = ZERO
    cond = []
    for f, w, y, u, b, r in zip(g, P, X0, U, field, STEPS, strict=True):
        tot += D * u - INC * ln(1 - y) + k * b
        h = (128 - D) * f + r * ln(w) + tot
        # h is the value for selecting now. v is the earlier optimum.
        y = 1 / (1 + ((v - h) / r).exp())
        v += r * ln(1 + ((h - v) / r).exp())
        cond.append(y)
    w = ONE
    for j in reversed(range(L)):
        cond[j] *= w
        w -= cond[j]
    require(w > 0 and all(a > 0 for a in cond), "posterior")
    return cond


def span(v):
    return mx(v) + mx(-x for x in v)


def prepare(D, s0, par, other, g, U, J, G, quartic):
    """Per-block coefficients before the optional coupling correction."""
    P, mu = dec(par[0]), dec(par[1])
    lam, w = dec(par[2:])
    X0 = revsum(P)
    nu = dec(other[1])
    R = [sum(map(abs, row)) for row in J]
    gamma = [sum(map(abs, row)) for row in G]
    field = [dot(row, nu) for row in J]
    coef = []
    cols = []
    laws = []
    for k in range(D + 1):
        p = posterior(D, g, P, X0, U, field, k)
        x = revsum(p)
        c = sum(
            pi * (r * ln(pi / wi) - (128 - D) * gain)
            for pi, r, wi, gain in zip(p, STEPS, P, g, strict=True)
        )
        c += sum(
            INC * (nlog(1 - y) + y * ln(1 - xi)) - D * u * y
            for y, xi, u in zip(x, X0, U, strict=True)
        )
        c += k * sum(
            (m / 2 - y) * f + quartic * r * (y - m) ** 4
            for m, y, f, r in zip(mu, x, field, R, strict=True)
        )
        coef.append((c + lam * k).exp() * comb(D, k))
        cols.append(x)
        laws.append(p)
    return (D, s0, coef, cols, mu, lam, w, R, gamma, X0), laws


def vertex(D, s0, par, other, q, g, U, J, G, quartic, prof):
    data, _ = prepare(D, s0, par, other, g, U, J, G, quartic)
    return finish(data, q, prof)


def finish(data, q, prof, frac=ZERO, orig=ONE, anchor=None):
    D, s0, coef, cols, mu, lam, w, R, gamma, X0 = data
    weights = [a * T**k * (1 - T) ** (D - k) for k, a in enumerate(coef)]
    H = sum(weights, Poly([]))
    H0 = H(s0)
    slope = H.derivative()(s0) / H0 - D * lam
    const = ln(H0) - D * lam * s0
    sL, sU = s0 - DS, s0 + DT
    require(0 < sL < sU < 1, "range")
    h1 = H.derivative()
    curvature = polymax(h1.derivative() * H - h1 * h1, H * H, sL, sU, 2 * D) / 2
    if frac != 0:
        # COUPLING.md, the two log normalizers and the binary divergence.
        require(0 < frac < 1 and sU < ONE / 2, "coupling parameters")
        const = (1 - frac) * const + frac * (ln(orig) - D * lam * s0)
        slope = (1 - frac) * slope - frac * D * lam
        curvature = (1 - frac) * curvature + frac * D / (2 * sL * (1 - sL))
    z = Poly([s0, 1])

    def secant(V):
        # (V(s)/H(s)-V(s0)/H(s0))/(s-s0).
        v = V(s0) / H0
        raw = (V - v * H)(z)
        require(raw[0].contains(0), "zero constant")
        return v, Poly([raw[i] for i in range(1, D + 1)])(T - s0)

    bounds = []
    for i, v in enumerate(tr(cols)):
        x0, B = secant(sum((f * y for f, y in zip(weights, v, strict=True)), Poly([])))
        dx2 = polymax(B * B, H * H, sL, sU, 2 * D)
        # Two degrees on the same side must use one common reference.
        ref = v[-1] if anchor is None else anchor[i]
        a = [k * (y - ref) for k, y in enumerate(v)]
        shifted = sum((f * y for f, y in zip(weights, a, strict=True)), Poly([]))
        require(shifted[0].contains(0), "multiple of s")
        w0, E = secant(Poly([shifted[k] / D for k in range(1, D + 1)]))
        n0 = w0 + ref - mu[i]
        dn2 = polymax(T * E * E, H * H, sL, sU, 2 * D)
        bounds.append((R[i], gamma[i], X0[i], x0, n0, dx2, dn2, span(v), span(a)))

    # Marked-weight polynomial excluding the zero word.
    F = Poly(terms(prof, D, q))
    dF = T * F.derivative()
    F0 = F(w.exp())
    mean = dF(w.exp()) / F0
    tilt = A(9) / 10
    variance = polymax(
        T * dF.derivative() * F - dF * dF,
        F * F,
        (w - tilt * DA).exp(),
        (w + tilt * DA).exp(),
        2 * D,
    )
    require(variance < VARIANCE, "variance")
    return frac, const, slope, curvature, bounds, w, ln(F0), mean


def quadratic(end, hcap, params, target, K, data):
    """Majorize the cost minus threshold, divided by h, by a quadratic."""
    a, c, z, _h0 = params
    h = end
    one, B, C, Z = [[A(int(i == j)) for i in range(4)] for j in range(4)]
    M = [[ZERO] * 4 for _ in range(4)]

    def add(f, x, y=None):
        if y is None:
            y = x
        for i in range(4):
            for j in range(4):
                M[i][j] += f * (x[i] * y[j] + y[i] * x[j]) / 2

    def vec(v, b, d, w):
        return [v, b, d, w]

    add((K + nlog(h) + nlog(1 - h) - target) / h, one)
    # Binary mutual information on the zero marks.
    require(
        a > DA and c > DA and h * (a + DA) < ONE / 2 and h * (c + DA) < ONE / 2,
        "zero box",
    )
    u = 1 - a - c + z
    I = (
        nlog(z)
        + nlog(a - z)
        + nlog(c - z)
        + nlog(u)
        - nlog(a)
        - nlog(1 - a)
        - nlog(c)
        - nlog(1 - c)
    )
    gamma = (z - a * c) / (a * c * (1 - a) * (1 - c))
    top = 1 + abs(gamma) * DA**2
    require(top < 2, "normalization")
    bound = mx(
        [
            (a + DA) * (c + DA) * z / (a * c * (2 - top)),
            (a + DA) * (z / a + DT),
            (c + DA) * (z / c + DT),
        ]
    )
    add(-I, one)
    add(-ln((a - z) * (1 - a) / (u * a)), one, B)
    add(-ln((c - z) * (1 - c) / (u * c)), one, C)
    add(-ln(z * u / ((a - z) * (c - z))), one, Z)
    add(gamma, B, C)
    eps = A(17) / 100
    f = 1 / (2 * bound * top**2)
    add(-f * (1 - eps), vec(ZERO, -z / a, -z / c, ONE))
    for y in [B, C]:
        add(f * (1 / eps - 1) * (z / (a * c) + abs(gamma) * bound) ** 2 * DA**2 / 2, y)

    for D, b, E, info in zip((DL, DR), (a, c), (B, C), data, strict=True):
        frac, const, slope, curve, rows, w, lF, m = info
        s = z / b
        lo, hi = b - DA, b + DA
        V = [x - s * y for x, y in zip(Z, E)]
        # H(h b) and a tilt of the nonzero word distribution.
        k = A(9) / 10
        add(
            ((1 - h * b) * lF - nlog(h * b) - nlog(1 - h * b) - D * (1 - h) * w)
            / (D * h),
            one,
        )
        add(
            (ln((1 - h * b) / (h * b)) - lF + k * ((1 - h * b) * m - D * (1 - h)) / h)
            / D,
            one,
            E,
        )
        add(
            (-1 / (hi * (1 - h * hi)) - 2 * k * m + k * k * VARIANCE * (1 - h * lo) / h)
            / (2 * D),
            E,
        )
        add(const / D, one, [b * x + y for x, y in zip(one, E)])
        add(slope / D, one, V)
        add(mx([curve / (D * lo), curve / (D * hi)]), V)
        # Reserve part of the divergence for the two squared residuals.
        caps = []
        r = ZERO
        for j, g, y, x, n, dx, dn, bx, bn in rows:
            cap = mx([ZERO, g - INC / (D * mx([y, hcap * hi]))])
            r += (D * hcap * hi * cap * bx**2 + j * bn**2 / (D * (s - DS))) / 4
            caps.append(cap)
        r /= 1 - frac
        require(r < 1, "divergence")
        for row, cap in zip(rows, caps, strict=True):
            j, g, y, x, n, dx, dn, bx, bn = row
            f = cap / (2 * (1 - r))
            l = j / (2 * (1 - r))
            eps = A(57) / 100
            add(
                f * (1 + eps) / h,
                [(h * b * x - y) * q + h * x * u for q, u in zip(one, E)],
            )
            add(f * (1 + 1 / eps) * h * dx, V)
            add(7 * l * hi * (s + DT) * n**2, one)
            add(l * 7 * dn / (6 * lo), V)
    # Eliminate the three free variables then check the constant.
    for i in (3, 2, 1):
        require(M[i][i] < 0, ("quadratic pivot", i, M[i][i]))
        for j in range(i):
            for k in range(i):
                M[j][k] -= M[j][i] * M[i][k] / M[i][i]
    return -M[0][0]


def check_row(left, row, profs, coupling=None):
    right, mode = row[:2]
    require(left < right and mode in (0, 1), "interval")
    ends = [1 / (1 + (A(t) / 10**6) ** 2) for t in (left, right)]
    if not mode:
        exterior(row[2], profs, ends)
        return
    item, tests = row[2:]
    angles, centers, Lp, Rp = item
    params = dec(centers)
    a, c, z, h0 = params
    require(0 < h0 < 1 and len(tests) == 8, "band")
    for j, b in enumerate([a, c]):
        for k, sign in enumerate([-1, 1]):
            lo = b - DA
            outside = tests[4 * j + 2 * k :]
            exterior(outside[0], profs, ends, j, sign, b + sign * DA)
            exterior(
                outside[1],
                profs,
                ends,
                j + 2,
                sign,
                (z / b + (-DS if sign < 0 else DT), lo),
            )

    q, g, target = charge(angles, STEPS)
    K, J, G, U, V = priors(dec(Lp[0]), dec(Rp[0]), dec(Lp[1]), dec(Rp[1]), z * h0)
    if coupling is not None:
        data = coupling(a, c, z, Lp, Rp, q, g, U, V, J, G, profs)
        return [quadratic(h, ends[0], params, target, K, data) for h in ends]
    total = sum(sum(map(abs, r)) for r in J)
    quartic = total * total.exp() / 4
    data = [
        vertex(DL, z / a, Lp, Rp, q, g, U, J, G, quartic, profs[0]),
        vertex(DR, z / c, Rp, Lp, q, g, V, tr(J), tr(G), quartic, profs[1]),
    ]
    return [quadratic(h, ends[0], params, target, K, data) for h in ends]


def proof(profs):
    b, y = old.circle_pair(407, 1546)
    c = ((1 - b) * RHO / 2 - 2 * (1 - X[0] * b - X[1] * y)) / (3 * (1 + b))
    print("T exponent", c, float(c))
    require(
        c == Q(4060987751010465853, 467619414973200000000) and c > Q(868438653, 10**11),
        "exponent",
    )
    base.X, base.RHO = X, RHO
    total = 0
    low = prior.LOW[:-1] + [(65500, 13, 30, 4, 20000)]
    for rows, lo, hi in [(low, 0, (67400, 10**5)), (prior.HIGH, 86000, (1, 0))]:
        for row, l, r in base.intervals(rows, lo, hi):
            total += base.pieces(*base.tail(row, *profs), l, r)
    print("tail pieces", total)
    pos = 674000
    count = tests = pivots = 0
    for row in json.loads(FILE.read_text()):
        margins = check_row(pos, row, profs)
        if margins is not None:
            require(all(10**7 * x > 3 for x in margins), ("entropy interval", pos))
            pivots += len(margins)
            tests += 8
        else:
            tests += 1
        count += 1
        pos = row[0]
    require(
        pos == 860000 and (total, count, tests, pivots) == (17, 47, 334, 82), "coverage"
    )
    print("middle intervals, exterior tests and quadratic forms", count, tests, pivots)


if __name__ == "__main__":
    proof([old.fixed_profile(), old.fixed_profile(old.MARKED_24)])
    print("PASS")
