"""Independent numerical audit for RECTANGLES.md, with a second interpolation.

Decimal arithmetic at 40 digits is diagnostic. The main proof uses the
integer comparisons in verify_rectangles.py. No optimization package needed.
"""

from decimal import Decimal as D
from decimal import getcontext
from functools import cache
from itertools import combinations
from math import comb

getcontext().prec = 40
L = D(2).ln()


def check(ok):
    if not ok:
        raise ValueError("audit failed")


def hankel(p, q, h):
    # Elimination over GF(2). The projection sends a_ij to e_(i+j).
    d = p + q - 1
    basis = {a: i for i, a in enumerate(combinations(range(d), h + 1))}
    pivots = {}
    for col in range(p):
        for I in combinations(range(d), h):
            v = 0
            for row in range(q):
                j = col + row
                if j not in I:
                    out = tuple(sorted(I + (j,)))
                    v |= 1 << (row * len(basis) + basis[out])
            while v:
                i = v.bit_length() - 1
                if i not in pivots:
                    pivots[i] = v
                    break
                v ^= pivots[i]
    check(len(pivots) == min(p * comb(d, h), q * comb(d, h + 1)))


def matrix_checks():
    n = 0
    for d in range(1, 11):
        for p in range(1, d + 1):
            for h in range(d):
                hankel(p, d + 1 - p, h)
                n += 1
    print(n, "Hankel ranks agree modulo 2")


@cache
def ln(x):
    return D(x).ln()


def lower(p, q, P, Q):
    d = P + Q - 1
    if q >= Q:
        return D(d) * min(P, p) / P
    if p >= P:
        return D(d) * q / Q
    # Subtract the columns killed in each exterior degree
    # from the total dimension, then normalize.
    e = p + q - 1
    amount = p * comb(d, Q - 1)
    for h in range(q, min(e, Q - 1) + 1):
        amount -= (p * comb(e, h) - q * comb(e, h + 1)) * comb(d - e, Q - 1 - h)
    return D(amount) / comb(d - 1, Q - 1)


def slopes(cols, fn):
    # Brute-force supporting lines to the graph.
    xs = [D(p) / q for p, q in cols]
    ys = [fn[p, q] / q for p, q in cols]
    out = {}
    for i, (p, q) in enumerate(cols):
        left = min(
            [(ys[i] - ys[j]) / (xs[i] - xs[j]) for j in range(i)] + [ys[i] / xs[i]]
        )
        right = max(
            [(ys[j] - ys[i]) / (xs[j] - xs[i]) for j in range(i + 1, len(cols))]
            + [D(0)]
        )
        if left > right:
            out[p, q] = (left - right) * p / (p + q - 1)
    return out


def test(b, c):
    d = 2**b
    shapes = [(p, q) for q in range(d, 0, -1) for p in range(1, d // q + 1)]
    cols = sorted((p, q) for p, q in shapes if p == d // q and q == d // p)
    T = D(1) + D(c)
    values = {}
    for p, q in shapes:
        m = ln(p * q) / (2 * b * L)
        f = (T - m - (T * (T - 2 * m)).sqrt()) / 2
        values[p, q] = (ln(p * q) / 2 - (T - 1) * b * L, ln(p) - ln(q), b * L * f)
    v = {r: [lower(*s, *r) for s in shapes] for r in cols}
    # Different geometric progression and tighter curvature estimate.
    nodes = [D(0)] + [D(1) / 2 * D("0.55") ** i for i in range(19, -1, -1)]
    costs = []
    tol = D("1e-25")
    for z in nodes:
        tgt = {
            s: (a + k * z + f * (1 - 4 * z * z)).exp()
            for s, (a, k, f) in values.items()
        }
        charges = slopes(cols, tgt)
        totals = [D(0)] * len(shapes)
        for r, x in charges.items():
            totals = [t + x * w for t, w in zip(totals, v[r])]
        check(all(t + tol >= tgt[s] for t, s in zip(totals, shapes)))
        costs.append(sum(charges.values()))
    worst = 0
    for i in range(len(costs) - 1):
        gap = nodes[i + 1] - nodes[i]
        worst = max(worst, max(costs[i : i + 2]) * (gap**2 * values[1, d][-1]).exp())
    check(worst + tol < 1)
    print(b, c, len(shapes), "margin", f"{1 - worst:.7g}")


if __name__ == "__main__":
    matrix_checks()
    for b, number in enumerate(
        [
            "069463482",
            "075745710",
            "080744194",
            "086371230",
            "091012570",
            "094824762",
            "097641360",
            "100087305",
        ],
        3,
    ):
        test(b, "0." + number)
