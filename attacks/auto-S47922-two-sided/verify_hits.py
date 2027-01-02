"""Outward-rounded checks for HITS.md, using the mark lists from MIXTURE.md."""

import json
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
from pathlib import Path

import verify_entropy as e
import verify_mixture as m
import verify_nonzero as nz
from verify_entropy import ONE, ZERO, A, dec, ln, mx, old, require, tr
from verify_mixture import DEG, FREQ, MARKS, vertex_data
from verify_nonzero import coefficient, least, rays, safe_credit, setup

X = old.circle_pair(7853, 27139)
RHO = Q(162466063, 10**9)
RATE = Q(171880416928108795355779, 19789689318761359920000000)
MAXHIT = 10
ETA = A(5) / 10
CAP = A(24) / 1000
AVG = A(14) / 10000
BETA = A(22) / 100
COUNTS = []


def fields(neigh, score, G, J, P, D, n0, cap, g, loss):
    """Produce a feasible label law for every retained weight and hit count."""
    benefits = []
    X0 = e.revsum(dec(P[0]))
    cum = ZERO
    payoff = []
    gamma = ZERO
    for i, (s, r, x0, prior, alpha, rew) in enumerate(
        zip(score, G, X0, dec(P[0]), e.STEPS, g, strict=True)
    ):
        L = coefficient(sum(map(abs, r)), x0, cap, n0, AVG)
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

    def full(w, hits):
        # Use the recursive entropy optimizer with a uniform price on all positive labels.
        C = gamma * (1 + 1 / ETA) * AVG / 2

        def bill(t):
            val = ZERO
            neg = ONE
            for z, r, b, jj in zip(payoff, e.STEPS, loss, benefits, strict=True):
                f = ((z - b * w - t - val + hits * jj) / r).exp()
                val += r * ln(1 + f)
                neg /= 1 + f
            p = 1 - neg
            return val + (t - C) * p, p

        val, portion = bill(C)
        if portion < CAP:
            require(val > 0 and portion > 0, "free probability")
            return val, portion
        a = C
        b = C + A(25)
        for k in range(14):
            t = (a + b) / 2
            _, u = bill(t)
            if not u < CAP:
                a = t
            else:
                b = t
        val, portion = bill(b)
        require(ZERO < portion < CAP, "soft choice")
        return val, portion

    return full


def soften(xi_radius, base, angles, h0, ab, z, profs, U, V, G, J, Lp, Rp, g):
    loss = rays(angles)
    a, _, c = ab
    ret = []
    tilted = []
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
        xi0 = (wOpp - z) / (1 - b) - xi_radius
        require(xi0 > 0, "lower bound")
        xi1 = (wOpp - z) / (1 - b) + xi_radius
        require(xi0 < xi1 < 1, "upper bound")

        @lru_cache(None)
        def entries(H, val=val, D=D):
            data = [val(H, k) for k in range(MAXHIT + 1)]
            # Monotone envelopes for the two opposite binomial bounds.
            upper = [mx([p for _, p in data[: k + 1]]) for k in range(MAXHIT + 1)]
            gains = [least([a for a, p in data[k:]]) for k in range(MAXHIT + 1)]
            return [(-v).exp() for v in gains], [(BETA * D * p).exp() for p in upper]

        def coeff(w, j, u, test=False, *, xi0=xi0, xi1=xi1, D=D, entries=entries):
            if u == 0 or not w or w - j >= 55:
                return u
            xi = xi1 if test else xi0
            col = entries(w - j)[int(test)]
            return u * sum(
                comb(D - j, k) * xi**k * (1 - xi) ** (D - j - k) * col[min(k, MAXHIT)]
                for k in range(D - j + 1)
            )

        ret.append(
            {w: [coeff(w, j, u) for j, u in enumerate(row)] for w, row in prof.items()}
        )
        tilted.append(
            {
                w: [coeff(w, j, u, True) for j, u in enumerate(row)]
                for w, row in prof.items()
            }
        )
    return ret, tilted


def project(M, a, c, z, bounds=None):
    rows = [
        [0, 1, 0, 0, 0],
        [0, 0, 1, 0, 0],
        [0, -z / a, 0, 1, 0],
        [0, 0, -z / c, 1, 0],
        [0, (c - z) / (1 - a), 1, -1, 0],
        [0, 1, (a - z) / (1 - c), -1, 0],
    ]
    X = [list(v) for v in M]
    dev = [ZERO] * len(rows)
    for i in (4, 3, 2, 1):
        piv = X[i][i]
        require(piv < 0, ("pivot", i, piv))
        if bounds is not None:
            for l, row in enumerate(rows):
                dev[l] -= row[i] ** 2 / piv
                for j in range(i):
                    row[j] -= row[i] * X[i][j] / piv
        for j in range(i):
            for k in range(i):
                X[j][k] -= X[i][j] * X[i][k] / piv
    height = X[0][0]
    if bounds is not None and not height < 0:
        for t, (f, d) in enumerate(zip(rows, dev, strict=True)):
            val = abs(f[0]) + (mx([height, ZERO]) * d).sqrt()
            bounds[t] = mx([bounds[t], val])
    return -height


def project_box(radii, a, c):
    # The rounded proposals are compared against the Arb bounds.
    def up(val):
        v = A(round(float(val) * 10000) + 1) / 10000
        require(v > val, "outward rounding")
        return v

    d = up(mx(radii[:2]))
    s = up(mx([radii[2] / (a - d), radii[3] / (c - d)]))
    xi = up(mx([radii[4] / (1 - a - d), radii[5] / (1 - c - d)]))
    return d, s, xi, up


def refine(ends, params, angles, Lp, Rp, q, g, target, K, J, G, U, V, profs):
    """Start with zero blocks alone and tighten the bounds on unresolved classes."""
    a1, a2, c, z, _ = params
    a = FREQ[0] * a1 + FREQ[1] * a2
    cache = []

    def forms(p, *, collect=False, soft=False, reserve=ZERO, shift=ZERO):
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
                g0, y, cap, D, AVG if soft else ZERO
            )

        return [
            m.quadratic(
                h,
                ends[0],
                params,
                target + shift,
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

    def test(ms, radii=None):
        return [project(M, a, c, z, radii) for M in ms]

    first = forms(profs, collect=True)
    rd = [ZERO] * 6
    vals = test(first, rd)
    if least(vals) > ZERO:
        return vals
    d, s, _, _ = project_box(rd, a, c)
    require(d < A(35) / 1000 and s < A(74) / 1000, ("first box", d, s))
    setup(35, 48, 74)
    reserve = A(32) / 100
    pending = forms(profs, reserve=reserve)
    count = 0
    for si in range(6):
        rd = [ZERO] * 6
        vals = test(pending, rd)
        if least(vals) > ZERO:
            break
        d, s, XI, up = project_box(rd, a, c)
        nz.TV = up(
            mx(
                [
                    (-least(vals) * D / (2 * reserve * (b - d))).sqrt()
                    for b, D in ((a, 26), (c, 23))
                ]
            )
        )
        e.DA = m.DA = d
        e.DS = e.DT = m.DS = m.DT = s
        p, tilted = soften(
            XI, cache, angles, ends[0], [a, a, c], z, profs, U, V, G, J, Lp, Rp, g
        )
        for alt in [tilted[:2] + profs[2:], profs[:2] + tilted[2:]]:
            bad = test(forms(alt, shift=BETA * AVG))
            require(least(bad) > ONE / 10**8, ("avg", si, least(bad)))
        reserve = A(37) / 100 if si < 5 else ZERO
        pending = forms(p, soft=True, reserve=reserve)
        vals = test(pending)
        count += 1
        if least(vals) > ZERO:
            break
    COUNTS.append(count)
    return vals


def first_tail(profs):
    from verify_mixture import COUNTS, Poly, factors

    l, r = 0, 42000
    u, v = map(e.rat, old.circle_pair(9041, 30894))
    x, y = map(e.rat, m.X)
    z = A(438440700) / 10**9
    W = 2 * (u + v)
    T = (1249 - 7678 * e.rat(m.RHO)) * e.LN2
    rows = []
    for D, n, pr, shift, t in zip(
        DEG, COUNTS, profs, (394965, 125117, 0), (z, z, -z), strict=True
    ):
        a = u - A(shift) / 10**8
        radius = (a * a + v * v).sqrt()
        lam = 4 * (radius - v) / W
        d = 4 * (radius - a * x - v * y) / W
        require(0 < a and shift >= 0 and 0 < lam < 1 and d >= 0, "tail positions")
        T -= n * (128 - D) * d * e.LN2
        rows.append((D, n, factors(D, [], [], [], pr, (-lam * e.LN2).exp(), t)))

    def passall(left, right, depth):
        v = Poly([left[0], right[0]])
        u = Poly([left[1], right[1]])
        rhs = (u * u + v * v) ** 897 * T.exp()
        lhs = Poly([1])
        for D, n, coeff in rows:
            F = sum((a * v**k * u ** (D - k) for k, a in enumerate(coeff)), Poly([]))
            lhs *= F**n
        if all(lhs[i] < rhs[i] for i in range(1795)):
            return 1
        require(depth < 12, ("first polynomial", left, right))
        a, b = left
        c, d = right
        mid = (a + c, b + d)
        return passall((2 * a, 2 * b), mid, depth + 1) + passall(
            mid, (2 * c, 2 * d), depth + 1
        )

    return passall((l, 10**6), (r, 10**6), 0)


def proof(profs):
    m.X, m.RHO = X, RHO
    nz.CAP = CAP
    x, y = X
    b, v = old.circle_pair(6718, 25423)
    rate = ((1 - b) * RHO / 2 - 2 * (1 - x * b - y * v)) / (3 * (1 + b))
    require(rate == RATE and rate > Q(868535196, 10**11), "T rate")
    print("T exponent", rate, float(rate))
    data = json.loads(Path(__file__).with_name("mixture.json").read_text())
    m.config(0)
    tails = data["tails"]
    require(len(tails) == 23 and tails[0][:2] == [0, 42000], "tail list")
    pieces = first_tail(profs)
    for start, end, section in ((42000, 625000, tails[1:15]), (848000, 0, tails[15:])):
        pos = start
        for row in section:
            require(
                pos == row[0] and (pos < row[1] or row[1] == end == 0), "tail endpoints"
            )
            pieces += m.tail(row, profs)
            pos = row[1]
        require(pos == end, "tail coverage")
    print("tail pieces", pieces)
    require(pieces == 23, "tail count")
    pos = 625000
    exterior = forms = dependent = twelve = 0
    COUNTS.clear()
    smallest = ONE
    stages = []
    for row in data["central"]:
        # Move the interface of two existing covers by one thousandth.
        if pos == 630000:
            require(row[0] == 634000, "old interface")
            row = [633000, *row[1:]]
        use_midpoint = (
            1510000 if pos in (749567, 751324, 753081, 797031) else pos + row[0]
        )
        paired = m.config(use_midpoint)
        if 711100 <= pos < 761692:
            setup(62, 48, 106)
        before = len(COUNTS)
        margins = m.check_row(pos, row, profs, paired, refine=refine)
        if margins is None:
            exterior += 1
        else:
            require(
                len(margins) == 4 and least(margins) > ONE / 10**8,
                ("margin", pos, margins),
            )
            exterior += 8
            forms += 4
            dependent += int(paired)
            twelve += int(e.L == 12)
            smallest = least([smallest, *margins])
        if len(COUNTS) > before:
            stages.append((pos, COUNTS[-1]))
        pos = row[0]
    require(
        pos == 848000
        and (len(data["central"]), exterior, forms, dependent, twelve)
        == (79, 597, 296, 28, 32),
        "coverage",
    )
    print(
        "central intervals, exterior tests, primary forms, coupled rows, 12-step rows",
        79,
        exterior,
        forms,
        dependent,
        twelve,
    )
    print("Refinements by left endpoint", stages)
    print("Smallest final margin", smallest)
    print(
        "Total number of four-variable forms",
        forms + 4 * len(COUNTS) + 12 * sum(COUNTS),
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
