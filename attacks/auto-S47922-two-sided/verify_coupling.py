"""Outward-rounded checks for COUPLING.md. Requires python-flint."""

import json
from fractions import Fraction as Q

import verify_entropy as e
from verify_entropy import (
    FILE,
    INC,
    ONE,
    ZERO,
    A,
    L,
    base,
    dot,
    ln,
    mx,
    old,
    prior,
    require,
    revsum,
    span,
    tr,
)

X = old.circle_pair(6242, 21651)
RHO = Q(161730805, 10**9)


def scores(raw):
    require(len(raw) == L and min(raw) >= 0 and sum(raw) > 0, "scores")
    return [A(sum(raw[:i])) / sum(raw) for i in range(L + 1)]


LEFT = scores([706, 721, 836, 1071, 1392, 1711, 1913, 1649])
RIGHT = scores([0, 1464, 1164, 1160, 1388, 1645, 1743, 1438])
SIGMA = [40, 55, 72, 87, 87, 97, 97, 97] + [100] * 16


def moments(p, x, F, mu):
    m = dot(p, F[1:])
    y = [f - m for f in F]
    cov = revsum([a * b for a, b in zip(p, y[1:], strict=True)])
    moments = []
    post = []
    for d in range(2, 5):
        v = [a * b**d for a, b in zip(p, y[1:], strict=True)]
        moments.append(sum(v) + (1 - x[0]) * y[0] ** d)
        post.append(
            INC
            * sum(
                a + (-b) ** d / (1 - c) ** (d - 1)
                for a, b, c in zip(revsum(v), cov, x, strict=True)
            )
        )
    return m, moments, cov, post, [y - z for y, z in zip(x, mu, strict=True)]


def penalty(w):
    require(0 < w <= 100, "sigma")
    if w == 100:
        return ONE / 3
    s = A(w) / 100
    return ((1 - s) * ln(1 - s) + s - s * s / 2 - s**3 / 6) / s**4


def improvement(a, b, l, J):
    ma, (v, t, w), X, _, f = a
    mb, _, Y, (c2, c3, c4), g = b

    def prod(x, y):
        return dot(x, [dot(r, y) for r in J])

    gain = prod(X, Y)
    residual = -prod(f, g)
    size = SIGMA[l - 1]
    mult = l * mx([ma * (1 - mb), mb * (1 - ma)])
    lim = A(size) / (100 * mult)
    u = v * c2 / 2
    r = t * c3 / 6
    b4 = (w + 3 * (l - 1) * v * v) * c4 * penalty(size)

    # Three clipped Newton steps propose a tilt. Only its feasibility and
    # the resulting quartic value enter the proof.
    def cap(x):
        return min(x.lower(), lim.lower())

    tau = cap(gain / (2 * u))
    for _ in range(3):
        tau = cap(
            tau
            + (gain - tau * (2 * u + tau * (-3 * r + 4 * b4 * tau)))
            / (2 * u + tau * (-6 * r + 12 * b4 * tau))
        )
    tau = (tau * 10**9).lower().floor() / 10**9
    require(tau >= 0 and 100 * tau * mult < size, "conditional probability")
    saving = tau * (gain - tau * (u + tau * (-r + tau * b4)))
    return 1 + residual - (residual - saving).exp()


def improve(ux, vy, J, f, h):
    M = [[improvement(a, b, l, J) for l, b in enumerate(vy, 1)] for a in ux]
    u = [dot(r, h) for r in M]
    v = [dot(r, f) for r in tr(M)]
    half = dot(f, u) / 2
    beta = (
        mx(
            span([a - b for a, b in zip(r, t, strict=True)])
            for i, r in enumerate(M)
            for t in M[:i]
        )
        / 4
    )
    beta = (beta * 10**7).upper().ceil() / 10**7
    return beta, [a - half for a in u], [a - half for a in v]


def side(data, laws, scores):
    D, s0, coef, cols, mu = data[:5]
    prob = [e * s0**k * (1 - s0) ** (D - k) for k, e in enumerate(coef)]
    extra = [moments(p, x, scores, mu) for p, x in zip(laws[1:], cols[1:], strict=True)]
    weights = [k * b for k, b in enumerate(prob) if k]
    return extra, [v / sum(weights) for v in weights], sum(prob)


def apply(data, prof, q, u, beta, orig):
    D, s0, coef = data[:3]
    frac = D * beta
    require(0 < frac < 1, "fraction")
    revised = [
        v * (-k * t / (1 - frac)).exp()
        for k, (v, t) in enumerate(zip(coef, [ZERO] + u, strict=True))
    ]
    return e.finish((D, s0, revised, *data[3:]), q, prof, frac, orig)


def coupled(a, c, z, Lp, Rp, q, g, U, V, J, G, profs):
    L0, p = e.prepare(e.DL, z / a, Lp, Rp, g, U, J, G, ZERO)
    R0, r = e.prepare(e.DR, z / c, Rp, Lp, g, V, tr(J), tr(G), ZERO)
    X, f, l0 = side(L0, p, LEFT)
    Y, h, r0 = side(R0, r, RIGHT)
    beta, u, v = improve(X, Y, J, f, h)
    return [apply(L0, profs[0], q, u, beta, l0), apply(R0, profs[1], q, v, beta, r0)]


def proof(profs):
    b, y = old.circle_pair(983, 3734)
    c = ((1 - b) * RHO / 2 - 2 * (1 - X[0] * b - X[1] * y)) / (3 * (1 + b))
    print("T exponent", c, float(c))
    require(
        c == Q(23546147355444207215353, 2711280314177876400000000)
        and c > Q(868451234, 10**11),
        "exponent",
    )
    e.X, e.RHO = X, RHO
    base.X, base.RHO = X, RHO
    total = 0
    low = prior.LOW[:-1] + [(65500, 13, 30, 4, 20000)]
    for rows, lo, hi in [(low, 0, (67400, 10**5)), (prior.HIGH, 86000, (1, 0))]:
        for row, l, r in base.intervals(rows, lo, hi):
            total += base.pieces(*base.tail(row, *profs), l, r)
    print("tail pieces", total)
    pos = 674000
    count = tests = pivots = correlated = 0
    for row in json.loads(FILE.read_text()):
        mode = 774400 <= pos < 823906
        correlated += int(mode)
        margins = e.check_row(pos, row, profs, coupled if mode else None)
        if margins is not None:
            require(all(10**7 * x > 1 for x in margins), ("entropy interval", pos))
            pivots += len(margins)
            tests += 8
        else:
            tests += 1
        count += 1
        pos = row[0]
    require(
        pos == 860000 and (total, count, tests, pivots) == (19, 47, 334, 82), "coverage"
    )
    require(correlated == 18, ("correlated rows", correlated))
    print(
        "intervals, exterior tests, quadratic forms, coupled rows",
        count,
        tests,
        pivots,
        correlated,
    )


if __name__ == "__main__":
    proof([old.fixed_profile(), old.fixed_profile(old.MARKED_24)])
    print("PASS")
