"""Outward-rounded verification of MIXTURE.md. Requires python-flint."""

import json
from fractions import Fraction as Q
from pathlib import Path

import verify_coupling as cpl
import verify_entropy as e
from verify_entropy import (
    ONE,
    SMALL,
    ZERO,
    A,
    Poly,
    charge,
    dec,
    ln,
    mx,
    nlog,
    old,
    priors,
    require,
    terms,
    tr,
)
from verify_split import MARKS as PREVIOUS
from verify_split import factors

DEG = (26, 25, 23)
COUNTS = (22, 13, 39)
FREQ = [A(D * n) / 897 for D, n in zip(DEG, COUNTS, strict=True)]
X = old.circle_pair(11138, 38491)
RHO = Q(162464497, 10**9)
MARKS = [PREVIOUS[0], old.MARKED, PREVIOUS[1]]
LEFT = [
    47071,
    47571,
    48071,
    55739,
    63573,
    71407,
    92809,
    103444,
    114078,
    127546,
    118745,
    109944,
]
RIGHT = [
    0,
    48790,
    97580,
    77584,
    77451,
    77318,
    92515,
    101080,
    109645,
    116177,
    106012,
    95847,
]


def config(mid2):
    """Select a proof by twice the interval midpoint, in millionths."""
    global STEPS, INC, DA, DS, DT
    e.X, e.RHO = X, RHO
    # The reciprocal is the left block count divided by the edge count.
    # Only charge() and priors() use this effective degree.
    e.DL, e.DR = A(897) / 35, 23
    DA, DS, DT = [A(i) / 1000 for i in (54 if mid2 < 1306000 else 61, 48, 106)]
    e.DA, e.DS, e.DT = DA, DS, DT
    e.VARIANCE = A(83) / 10
    long = 1488000 <= mid2 < 1604000
    dependent = 1510000 <= mid2 < 1590000
    e.L = cpl.L = 12 if long else 8
    INC = e.INC = cpl.INC = A(345 if long else 310) / (1000 * e.L)
    STEPS = e.STEPS = [INC * (i + 1) for i in range(e.L)]
    if dependent:
        require(long, "conditional scores")
        cpl.LEFT, cpl.RIGHT = cpl.scores(LEFT), cpl.scores(RIGHT)
    return dependent


def scale(v, b):
    return [a * b for a in v]


def mix(*args):
    return [sum(t) for t in zip(*args, strict=True)]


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
    for D, w, v, lam, prof, wt in zip(
        DEG, (w1, w1, w2), layers, (ell[0], ell[0], ell[1]), profs, FREQ, strict=True
    ):
        a, b = ONE, ONE
        for z, u, r in zip(dec(v), SMALL, g, strict=True):
            require(0 <= z < 1, "probability")
            a = (
                -u * ln((1 - z) * (-ln(a) / u).exp() + z * ((128 - D) * r / u).exp())
            ).exp()
            b *= (-u * ln(1 - z)).exp()
        F = Poly(terms(prof, D, q))(w.exp())
        val += wt * ln(a * (D * lam).exp() + b * F) / D
    for h in endpoints:
        cost = val + h * offset - (1 - h) * (w1 + w2) + nlog(h) + nlog(1 - h)
        require(cost < target, ("outside", j, sgn, cost - target))


def vertex_data(a1, a2, c, z, Lp, Rp, q, g, U, V, J, G, profs, coupled, *, cache=None):
    """Normalize the pooled reference seen from an edge between zero blocks."""
    a = FREQ[0] * a1 + FREQ[1] * a2
    total = sum(sum(map(abs, r)) for r in J)
    quarto = ZERO if coupled else total * total.exp() / 4
    raw = [e.prepare(D, z / a, Lp, Rp, g, U, J, G, quarto) for D in DEG[:2]]
    raw.append(e.prepare(23, z / c, Rp, Lp, g, V, tr(J), tr(G), quarto))
    anchor = raw[0][0][3][-1]
    if not coupled:
        return [
            e.finish(b, q, f, anchor=anchor if i < 2 else None)
            for i, ((b, _), f) in enumerate(zip(raw, profs, strict=True))
        ], ZERO
    left, edge, orig = [], [], []
    for (data, p), a0, wt in zip(raw[:2], (a1, a2), FREQ[:2], strict=True):
        D, s0, coef = data[:3]
        extra, _, normal = cpl.side(data, p, cpl.LEFT)
        orig.append(normal)
        left += extra
        edge += [
            wt * a0 * k * y * s0**k * (1 - s0) ** (D - k) / (normal * D)
            for k, y in enumerate(coef)
            if k
        ]
    mu = [x / sum(edge) for x in edge]
    right, nu, rn = cpl.side(*raw[2], cpl.RIGHT)
    orig.append(rn)
    beta, u, v = cpl.improve(left, right, J, mu, nu)
    result = []
    for i, ((data, _), prof, adj, n0) in enumerate(
        zip(raw, profs, [u[:26], u[26:], v], orig, strict=True)
    ):
        phi = beta * (26 if i < 2 else 23)
        require(0 < phi < 1, "entropy reserve")
        coef = [
            f * (-k * t / (1 - phi)).exp()
            for k, (f, t) in enumerate(zip(data[2], [ZERO] + adj, strict=True))
        ]
        if cache is not None:
            cache.append((data[3], coef, data[1]))
        result.append(
            e.finish(
                (*data[:2], coef, *data[3:]),
                q,
                prof,
                phi,
                n0,
                anchor if i < 2 else None,
            )
        )
    return result, beta


def quadratic(
    end,
    hcap,
    params,
    target,
    K,
    data,
    beta,
    sel,
    *,
    reserve=ZERO,
    adjust=None,
    return_matrix=False,
):
    """Majorize the cost minus threshold, divided by h, by a quadratic."""
    a1, a2, c, z, _h0 = params
    a = FREQ[0] * a1 + FREQ[1] * a2
    h = end
    one, B, C, Z, Dlt = [[A(int(i == j)) for i in range(5)] for j in range(5)]
    M = [[ZERO] * 5 for _ in range(5)]

    def add(f, x, y=None):
        if y is None:
            y = x
        for i in range(5):
            for j in range(5):
                M[i][j] += f * (x[i] * y[j] + y[i] * x[j]) / 2

    def vec(v, b, d, w):
        return [v, b, d, w, ZERO]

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

    for first, b, E, idx in ((True, a, B, [0, 1]), (False, c, C, [2])):
        s = z / b
        lo, hi = b - DA, b + DA
        capD = DEG[idx[0]]
        V = mix(Z, scale(E, -s))
        slope0 = sum(FREQ[i] * (a1, a2, c)[i] * data[i][2] / DEG[i] for i in idx) / b
        add(slope0, one, V)
        curve = mx(data[i][3] / DEG[i] for i in idx)
        add(mx([curve / lo, curve / hi]), V)
        ker = A(9) / 10
        variance = e.VARIANCE * ker**2 / 2
        add(variance * (sum(FREQ[i] / DEG[i] for i in idx) / h - lo / capD), E)
        # Split the divergence of the binary zero indicators by the chain rule.
        add(-1 / (2 * capD * hi * (1 - h * hi)), E)
        blocks = []
        for i in idx:
            D, pr, bi = DEG[i], FREQ[i], (a1, a2, c)[i]
            frac, const, slope, _, rows, w, lF, m = data[i]
            require(0 < h * bi < 1 and hi < pr, "degree box")
            Bi = mix(E, scale(Dlt, (FREQ[1], -FREQ[0], ZERO)[i]))
            Yi = mix(scale(one, bi), Bi)
            add(
                pr
                * (
                    (1 - h * bi) * lF
                    - nlog(h * bi)
                    - nlog(1 - h * bi)
                    - D * (1 - h) * w
                )
                / (D * h),
                one,
            )
            add(pr * (ln((1 - h * bi) / (h * bi)) - lF) / D, one, Bi)
            add(pr * ker * ((1 - h * bi) * m - D * (1 - h)) / (D * h), one, E)
            add(-2 * h * pr * (ONE / D - ONE / capD), Bi)
            add(-pr * ker * m / D, Bi, E)
            add(pr * const / D, one, Yi)
            if first:
                # Test both endpoints for the common reciprocal in the linear term.
                add(pr * (slope / D - slope0) / sel, Bi, V)
                if i == 0:
                    add(
                        -2 * (ONE / capD - beta) * pr**2 / hi,
                        mix(Bi, scale(E, -bi / b)),
                    )
            blocks.append((D, pr, Yi, rows))
        # The averaged residuals share an anchor on both left degrees.
        res = []
        omega = ZERO
        for r0 in zip(*(item[-1] for item in blocks), strict=True):
            j, g, y = r0[0][:3]
            if adjust is None:
                g = mx([ZERO, g - INC / (capD * mx([y, hcap * hi]))])
            else:
                g = adjust(g, y, hcap * hi, capD)
            bx = mx(D * row[7] ** 2 for (D, *_), row in zip(blocks, r0, strict=True))
            bn = mx(row[8] ** 2 / D for (D, *_), row in zip(blocks, r0, strict=True))
            omega += (hcap * hi * g * bx + j * bn / (s - DS)) / 4
            dx = mx(row[5] for row in r0)
            dn = mx(row[6] for row in r0)
            Mlhs = mix(
                scale(one, -y),
                *(
                    scale(Yi, h * w * row[3])
                    for (_, w, Yi, _), row in zip(blocks, r0, strict=True)
                ),
            )
            N = mix(
                *(
                    scale(Yi, w * row[4])
                    for (_, w, Yi, _), row in zip(blocks, r0, strict=True)
                )
            )
            res.append((j, g, Mlhs, N, dx, dn))
        require(0 <= reserve < 1 - frac, "unspent divergence")
        omega /= 1 - frac - reserve
        require(omega < 1, ("divergence", omega))
        for j, g, M0, N0, dx, dn in res:
            f = g / (2 * (1 - omega))
            l = j / (2 * (1 - omega))
            eps = A(57) / 100
            add(f * (1 + eps) / h, M0)
            add(f * (1 + 1 / eps) * h * dx, V)
            add(7 * l * (s + DT) / lo, N0)
            add(l * 7 * dn / (6 * lo), V)
    if return_matrix:
        return M
    # Eliminate the four free variables then check the constant.
    for i in (4, 3, 2, 1):
        require(M[i][i] < 0, ("quadratic pivot", i, M[i][i]))
        for j in range(i):
            for k in range(i):
                M[j][k] -= M[j][i] * M[i][k] / M[i][i]
    return -M[0][0]


def check_row(left, row, profs, coupling=None, *, refine=None):
    right, mode = row[:2]
    require(left < right and mode in (0, 1), "interval")
    ends = [1 / (1 + (A(t) / 10**6) ** 2) for t in (left, right)]
    if not mode:
        exterior(row[2], profs, ends)
        return
    item, tests = row[2:]
    angles, centers, Lp, Rp = item
    params = dec(centers)
    a1, a2, c, z, h0 = params
    a = FREQ[0] * a1 + FREQ[1] * a2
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
    if coupling and refine is not None:
        return refine(ends, params, angles, Lp, Rp, q, g, target, K, J, G, U, V, profs)
    data, beta = vertex_data(a1, a2, c, z, Lp, Rp, q, g, U, V, J, G, profs, coupling)
    return [
        quadratic(h, ends[0], params, target, K, data, beta, sel)
        for h in ends
        for sel in (a - DA, a + DA)
    ]


def tail(row, profs):
    l, r, angles, raw, prob = row
    steps = SMALL if len(angles) > 1 else []
    q, g, target = charge(angles, steps)
    z = A(raw) / 10**9

    def passall(left, right, depth):
        # Projective coordinates with nonnegative coefficients.
        v = Poly([left[0], right[0]])
        u = Poly([left[1], right[1]])
        rhs = (u * u + v * v) ** 897 * (897 * target).exp()
        lhs = Poly([1])
        for D, t, n, p, pr in zip(DEG, (z, z, -z), COUNTS, prob, profs, strict=True):
            coeff = factors(D, g, steps, p, pr, q, t)
            F = sum((a * v**k * u ** (D - k) for k, a in enumerate(coeff)), Poly([]))
            lhs *= F**n
        if all(lhs[i] < rhs[i] for i in range(1795)):
            return 1
        require(depth < 12, ("polynomial", l, r, left, right))
        a, b = left
        c, d = right
        mid = (a + c, b + d)
        return passall((2 * a, 2 * b), mid, depth + 1) + passall(
            mid, (2 * c, 2 * d), depth + 1
        )

    return passall((l, 10**6), (r, 10**6) if r else (10**6, 0), 0)


def proof(profs):
    x, y = X
    b, v = old.circle_pair(6718, 25423)
    c = ((1 - b) * RHO / 2 - 2 * (1 - x * b - y * v)) / (3 * (1 + b))
    require(
        c == Q(27658945958538723061529, 3184642139502061680000000)
        and c > Q(868510330, 10**11),
        "exponent",
    )
    print("T exponent", c, float(c))
    data = json.loads(Path(__file__).with_name("mixture.json").read_text())
    config(0)
    rows = data["tails"]
    require(len(rows) == 23, "tail intervals")
    pieces = 0
    for lo, hi, section in [(0, 625000, rows[:15]), (848000, 0, rows[15:])]:
        pos = lo
        for row in section:
            require(
                pos == row[0] and (pos < row[1] or row[1] == hi == 0), "tail endpoints"
            )
            pieces += tail(row, profs)
            pos = row[1]
        require(pos == hi, "tail coverage")
    require(pieces == 24, "tail pieces")
    print("tail pieces", pieces)
    pos = 625000
    outside = forms = paired = twelve = 0
    for row in data["central"]:
        dependent = config(pos + row[0])
        margins = check_row(pos, row, profs, dependent)
        if margins is not None:
            require(
                len(margins) == 4 and min(margins) > ONE / 10**6,
                ("margin", pos, margins),
            )
            forms += 4
            outside += 8
            paired += int(dependent)
            twelve += int(e.L == 12)
        else:
            outside += 1
        pos = row[0]
    require(
        pos == 848000
        and (len(data["central"]), outside, forms, paired, twelve)
        == (79, 597, 296, 24, 32),
        "coverage",
    )
    print(
        "central intervals, exterior tests, quadratic forms, dependent rows, twelve-step rows",
        79,
        outside,
        forms,
        paired,
        twelve,
    )


if __name__ == "__main__":
    require(tuple(map(len, MARKS)) == DEG, "mark counts")
    require(
        [D * n for D, n in zip(DEG, COUNTS, strict=True)] == [572, 325, 897],
        "edge counts",
    )
    require(
        sum(COUNTS) * 128 - 2 * 897 == 7678 and sum(COUNTS) * 29 - 897 == 1249,
        "parameters",
    )
    print("Largest enumeration list has 16,384 words.")
    proof([old.fixed_profile(s) for s in MARKS])
    print("PASS")
