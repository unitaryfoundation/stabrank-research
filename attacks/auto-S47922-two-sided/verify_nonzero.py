"""Rigorous check of NONZERO.md using the stored intervals of MIXTURE.md."""

import json
from fractions import Fraction as Q
from pathlib import Path

import verify_entropy as e
import verify_mixture as m
from verify_entropy import ONE, ZERO, A, dec, ln, mx, old, require, tr
from verify_mixture import DEG, FREQ, MARKS, vertex_data

X = old.circle_pair(1099, 3798)
RHO = Q(162464455, 10**9)
RATE = Q(1346489565969950784091, 155032002617664048000000)
CAP = A(16) / 1000
ETA = A(91) / 100
GUESS = A(5) / 2
TV = A(86) / 1000
RESERVE = A(32) / 100


def least(vs):
    return min(x.lower() for x in vs)


def coefficient(norm, prior, cap, degree, added):
    v = (2 * prior + mx([prior, cap]) + added) / 3
    require(0 < v < ONE / 2, "curvature range")
    return mx([ZERO, norm - e.INC / (degree * v * (1 - v))])


def rays(angles):
    u, v = map(e.rat, old.circle_pair(*angles[0]))
    W = 2 * (u + v)
    V = v
    prev = ZERO
    diff = []
    for i, t in zip(angles[1:], e.STEPS, strict=True):
        a, b = map(e.rat, old.circle_pair(*i))
        require(u * b > v * a, "angles strictly decrease")
        w = (t - prev) * W / (2 * (a + b))
        u, v, prev = u + w * a, v + w * b, t
        gap = 4 * e.LN2 / W * (1 - V * (u * u + v * v).sqrt() / v)
        require(0 < gap < e.LN2, "gap")
        diff.append(gap)
    return diff


def safe_credit(points, bound, J0):
    """Compute b_i and r_i of Section 3, rounding credits down."""
    credit = []
    floor = ONE
    for laws, coef, ss in points:
        D = len(laws) - 1
        B = [sum(e.dot(r, p) for r in J0) for p in laws]
        floor = least([floor, *B])
        credit.append((D, B, ss, coef))
    bd = mx([ZERO, -floor, CAP * bound / 2])
    estimates = []
    for D, B, ss, coef in credit:
        s = ss - m.DS
        base = [bd + x for x in B]
        # take a monotone minorant, then discount with (1-k/D)
        f = [least(base[k:]) for k in range(D + 1)]
        weights = [(D - k) * s**k * (1 - s) ** (D - k) * t for k, t in enumerate(coef)]
        pred = e.dot(f, weights) / sum(weights)
        estimates.append(pred)
    avg = least(estimates)
    spread = ZERO
    for D, B, ss, coef in credit:
        R = [(bd + x - avg) * (1 - A(k) / D) for k, x in enumerate(B)]
        spread = mx([spread, mx(R) - least(R)])
    good = max(
        ZERO,
        (avg - spread * TV / (1 - points[0][2] - m.DT)).lower(),
        (bd + floor).lower(),
    )
    require(CAP * (bd + mx(x for t in credit for x in t[1])) < A("0.01"), "credit cap")
    return bd, A(995) / 1000 * good


def fields(neigh, score, G, J, P, D, n0, cap, g, loss):
    """Build the recursion for (6) and the credit per eligible position."""
    benefits = []
    X0 = e.revsum(dec(P[0]))
    cum = ZERO
    payoff = []
    gamma = ZERO
    for i, (s, r, x0, prior, alpha, rew) in enumerate(
        zip(score, G, X0, dec(P[0]), e.STEPS, g, strict=True)
    ):
        L = coefficient(sum(map(abs, r)), x0, cap, n0, CAP)
        gamma += D * L
        cum += D * s - e.INC * ln(1 - x0)
        bound = ZERO
        tot = ZERO
        for j in range(len(score)):
            tot += sum(z[j] for z in J[: i + 1])
            bound = mx([bound, -tot])
        bound, gain = safe_credit(neigh, bound, J[: i + 1])
        benefits.append(gain)
        payoff.append(cum + (128 - D) * rew + alpha * ln(prior) - D * bound)

    def full(w):
        # Use the recursive entropy optimizer with a uniform price on all positive labels.
        C = gamma * (1 + 1 / ETA)

        def bill(t):
            val = ZERO
            neg = ONE
            bonus = ZERO
            for z, r, b, jj in zip(payoff, e.STEPS, loss, benefits, strict=True):
                f = ((z - b * w - t - val + GUESS * jj) / r).exp()
                val += r * ln(1 + f)
                neg /= 1 + f
                bonus = (bonus + f * jj) / (1 + f)
            p = 1 - neg
            return val + t * p - C * p * p / 2 - GUESS * bonus, p, bonus

        a = ZERO
        b = A(12)
        for k in range(13):
            t = (a + b) / 2
            _, u, _ = bill(t)
            if t < C * u or u > CAP:
                a = t
            else:
                b = t
        val, portion, reward = bill(b)
        require(ZERO < portion < CAP, "soft choice")
        return (val, reward)

    return full


def soften(base, angles, h0, ab, z, profs, U, V, G, J, Lp, Rp, g):
    loss = rays(angles)
    a, _, c = ab
    ret = []
    for i, (D, b, prof) in enumerate(zip(DEG, ab, profs, strict=True)):
        left = i < 2
        val = fields(
            base[2:] if left else base[:2],
            U if left else V,
            G if left else tr(G),
            J if left else tr(J),
            Lp if left else Rp,
            D,
            26 if left else 23,
            h0 * (b + m.DA),
            g,
            loss,
        )
        wOpp = c if left else a
        xi0 = (wOpp - m.DA) * (1 - z / wOpp - m.DT) / (1 - b + m.DA)
        require(xi0 > 0, "lower bound")
        discount = {}
        for k in range(32 - D, 55):
            gain, reward = val(k)
            discount[k] = ((-gain).exp(), (-xi0 * reward).exp())

        def coeff(w, j, u, discount=discount, D=D):
            if u == 0 or w == 0 or w - j >= 55:
                return u
            d, r = discount[w - j]
            return u * d * r ** (D - j)

        ret.append(
            {w: [coeff(w, j, u) for j, u in enumerate(row)] for w, row in prof.items()}
        )
    return ret


def project(M, a, c, z, diam=None):
    # bounds on coefficients in region M>=0 by completing squares
    rows = [
        [0, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [0, -z / a, 0, 1, 0],
        [0, 0, -z / c, 1, 0],
    ]
    X = [list(v) for v in M]
    dev = [ZERO] * 4
    for i in (4, 3, 2, 1):
        piv = X[i][i]
        require(piv < 0, ("pivot", i, piv))
        if diam:
            for l, row in enumerate(rows):
                dev[l] -= row[i] ** 2 / piv
                for j in range(i):
                    row[j] -= row[i] * X[i][j] / piv
        for j in range(i):
            for k in range(i):
                X[j][k] -= X[i][j] * X[i][k] / piv
    height = X[0][0]
    if diam and not height < 0:
        radii = [diam[0]] * 2 + [diam[1] * (v - m.DA) for v in (a, c)]
        for t, (f, d, r) in enumerate(zip(rows, dev, radii)):
            slack = r - abs(f[0])
            require(
                slack > 0 and slack**2 > height * d, ("radius", t, slack, height * d)
            )
    return -height


def setup(d, s0, s1):
    e.DA = m.DA = A(d) / 1000
    e.DS = m.DS = A(s0) / 1000
    e.DT = m.DT = A(s1) / 1000


def refine(ends, params, angles, Lp, Rp, q, g, target, K, J, G, U, V, profs):
    """Restrict the classes using zero-only bounds before changing the labels."""
    a1, a2, c, z, _ = params
    a = FREQ[0] * a1 + FREQ[1] * a2
    cache = []

    def forms(p, *, collect=False, soft=False, reserve=ZERO):
        data, beta = vertex_data(
            a1,
            a2,
            c,
            z,
            Lp,
            Rp,
            q,
            g,
            U,
            V,
            J,
            G,
            p,
            True,
            cache=cache if collect else None,
        )

        def adjust(g0, y, cap, D):
            return (1 + ETA if soft else ONE) * coefficient(
                g0, y, cap, D, CAP if soft else ZERO
            )

        return [
            m.quadratic(
                h,
                ends[0],
                params,
                target,
                K,
                data,
                beta,
                sel,
                reserve=reserve,
                adjust=adjust,
                return_matrix=True,
            )
            for h in ends
            for sel in (a - m.DA, a + m.DA)
        ]

    def test(ms, diam=None):
        return [project(M, a, c, z, diam) for M in ms]

    # If the zero-only calculation already suffices, keep it.
    first = forms(profs, collect=True)
    vals = test(first)
    if least(vals) > A("1e-7"):
        return vals
    test(first, (A(32) / 1000, A(66) / 1000))
    setup(32, 48, 66)
    middle = test(forms(profs, reserve=RESERVE), (A(17) / 1000, A(26) / 1000))
    setup(17, 26, 26)
    for b, D in ((a, 26), (c, 23)):
        require(-least(middle) * D < 2 * TV**2 * RESERVE * (b - m.DA), "TV budget")

    p = soften(cache, angles, ends[0], [a, a, c], z, profs, U, V, G, J, Lp, Rp, g)
    return test(forms(p, soft=True))


def proof(profs):
    m.X, m.RHO = X, RHO
    x, y = X
    b, v = old.circle_pair(6718, 25423)
    rate = ((1 - b) * RHO / 2 - 2 * (1 - x * b - y * v)) / (3 * (1 + b))
    require(rate == RATE and rate > Q(868523623, 10**11), "T rate")
    print("T exponent", rate, float(rate))
    data = json.loads(Path(__file__).with_name("mixture.json").read_text())
    m.config(0)
    rows = data["tails"]
    require(len(rows) == 23, "tail intervals")
    pieces = 0
    for lo, hi, section in [(0, 625000, rows[:15]), (848000, 0, rows[15:])]:
        pos = lo
        for row in section:
            require(
                pos == row[0] and (pos < row[1] or row[1] == hi == 0), "tail endpoints"
            )
            pieces += m.tail(row, profs)
            pos = row[1]
        require(pos == hi, "tail coverage")
    require(pieces == 25, "tail pieces")
    print("tail pieces", pieces)
    pos = 625000
    outside = forms = paired = twelve = 0
    refined = []
    smallest = ONE
    for row in data["central"]:
        dependent = m.config(
            max(pos + row[0], 1510000) if pos == 753081 else pos + row[0]
        )
        if 715400 <= pos < 754838:
            setup(62, 48, 106)
        margins = m.check_row(pos, row, profs, dependent, refine=refine)
        if m.DA < A(20) / 1000:
            refined.append(pos)
        if margins is not None:
            require(
                len(margins) == 4 and least(margins) > ONE / 10**8,
                ("margin", pos, margins),
            )
            smallest = least([smallest, *margins])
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
        == (79, 597, 296, 25, 32),
        "coverage",
    )
    print("Refined intervals start at", refined, "smallest final margin", smallest)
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
        [D * n for D, n in zip(DEG, m.COUNTS, strict=True)] == [572, 325, 897],
        "edge counts",
    )
    require(
        sum(m.COUNTS) * 128 - 2 * 897 == 7678 and sum(m.COUNTS) * 29 - 897 == 1249,
        "parameters",
    )
    print("Largest enumeration list has 16,384 words.")
    proof([old.fixed_profile(s) for s in MARKS])
    print("PASS")
