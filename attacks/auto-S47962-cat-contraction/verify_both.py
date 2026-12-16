"""Check Section 36 by grouping one or two final letters on each path."""

from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache

import verify_offsets as old
from verify_offsets import DEN, ENDPOINTS, R, check, credit, inputs, last, previous, v

GOAL = 2659075000
PRICE = Q(352386063792385151781174821413510467349653, 5529628284500000000)
EMPTY = (0,) * 7


def window(triples, length):
    # A second A immediately before the last one.
    ans = {}
    for (a, b, c), mass, letters in triples:
        qty, rem = divmod(mass * (length - 1 - letters), length - 1)
        check(not rem, "two-letter multiplicity")
        if qty:
            ans[a] = (b, c, qty)
    check(sum(h for i, j, h in ans.values()) == 3 ** (length - 2), "shorter prefixes")
    return ans


RIGHT = window(ENDPOINTS, 25)
PARENTS = defaultdict(list)
for i, (j, k, _) in RIGHT.items():
    for t in (i, j, k):
        PARENTS[t].append(i)


def product(R, a, b, c, i, j, k):
    x, y, z = R[a], R[b], R[c]
    return all(x[i] * w[t] == w[i] * x[t] for w in (y, z) for t in (j, k))


def transpose(W):
    return W[3:6] + W[:3] + W[6:]


@lru_cache(maxsize=65536)
def move(X, Y, Z):
    # Extra saving when one of the rows across the three arrays
    # can be taken in the first column. All values are in triple units.
    a, b, c = X[:3]
    if not a + b + c or not X[4] + X[5]:
        return 0

    def costs(W):
        h, k, l, _, s, t, p = W
        d = p - h - k - l
        return (
            min(p - s - t, d + part)
            for part in (h, k, h + k, l, h + l, k + l, h + k + l)
        )

    take = (a, b, a + b, c, a + c, b + c, a + b + c)
    return max(
        0, max(g - u - v - w for g, u, v, w in zip(take, costs(X), costs(Y), costs(Z)))
    )


def grids(R, loss, first=ENDPOINTS):
    hh = {}
    base = before = simultaneous = both = 0
    sizes = old.n if first is ENDPOINTS else old.m
    left = window(first, 25 if first is ENDPOINTS else 23)
    labels = {a: (a, b, c) for (a, b, c), _, _ in first}
    for z, row in R.items():
        hits = loss.get(z, {})
        ledger = {}
        for (i, j, k), h, _ in ENDPOINTS:
            if i in row and j in row and k in row:
                rate = credit(row[i], row[j], row[k])
                base += sizes[z] * (h - hits.get(i, 0)) * rate
                ledger[i] = rate
        hh[z] = ledger

    stack = {}
    for (a, b, c), u, _ in first:
        if not (a in hh or b in hh or c in hh):
            continue
        A, B, C = hh.get(a, {}), hh.get(b, {}), hh.get(c, {})
        d, e, f = loss.get(a, {}), loss.get(b, {}), loss.get(c, {})
        x, y, z = R.get(a, {}), R.get(b, {}), R.get(c, {})
        down = {t: credit(x[t], y[t], z[t]) for t in x.keys() & y.keys() & z.keys()}
        table = {}
        stack[a] = table
        for (i, j, k), h, _ in ENDPOINTS:
            p, t, s = A.get(i, 0), B.get(i, 0), C.get(i, 0)
            l, m, n = down.get(i, 0), down.get(j, 0), down.get(k, 0)
            high = max(p + t + s, l + m + n)
            if not high:
                continue
            valid = u * max(0, h - d.get(i, 0) - e.get(i, 0) - f.get(i, 0))
            base += valid * (high - p - t - s)
            if p and l and p == t == s and l == m == n and product(R, a, b, c, i, j, k):
                new = 3 * (p + l - (p * l + DEN - 1) // DEN)
                simultaneous += valid * (new - high)
                high = new
            table[i] = (p, t, s, l, m, n, high)
        for i, X in table.items():
            if i not in RIGHT:
                continue
            j, k, h = RIGHT[i]
            h -= d.get(i, 0) + e.get(i, 0) + f.get(i, 0)
            if h > 0:
                before += u * h * move(X, table.get(j, EMPTY), table.get(k, EMPTY))

    # The earlier left move can help only if the first row of
    # arrays has an eligible column. Check each candidate block once.
    for a, (b, c, u) in left.items():
        A = stack.get(a, {})
        candidates = set()
        for i, W in A.items():
            if W[1] + W[2] and sum(W[3:6]):
                candidates.update(PARENTS[i])
        if not candidates:
            continue
        B = stack.get(b, {})
        C = stack.get(c, {})
        missing = Counter()
        for t in set(labels[a] + labels[b] + labels[c]):
            missing.update(loss.get(t, {}))
        for i in candidates:
            j, k, h = RIGHT[i]
            h -= missing[i]
            if h <= 0:
                continue
            g = [[row.get(t, EMPTY) for t in (i, j, k)] for row in (A, B, C)]
            vert = sum(
                move(transpose(x), transpose(y), transpose(z)) for x, y, z in zip(*g)
            )
            horiz = sum(move(*row) for row in g)
            both += u * h * max(0, vert - horiz)
    if first is not ENDPOINTS:
        print(
            "Ordinary, joint factor, earlier right, choice of side",
            3 * base,
            3 * simultaneous,
            3 * before,
            3 * both,
        )
    return (
        3 * (base + simultaneous + before + both),
        3 * (base + simultaneous),
        3 * (before + both),
    )


def verify(return_counts=False):
    data, prefixes = last.verify()
    old.EXTRA.update(old.catalogue())
    direct, products, single = old.all_savings(grids)
    check(direct == Q(10002537225716963362563787971, DEN), "outside")
    check(set(single) == set(data[1]) and len(products) == 730, "coverage")
    uncombined = single.copy()
    for ref in single:
        single[ref] += prefixes.get(ref, 0)
    groups = inputs("both")
    check(
        v.ints(groups) and list(map(len, groups)) == [30, 45, 44, 47, 50, 1],
        "test sizes",
    )
    table, values, lower = previous.p.strengthen(
        previous.deduct(data, products), single
    )
    previous.w.verify_tests(table, values, lower, groups, GOAL)
    price = previous.PRICE - direct - Q((GOAL - previous.GOAL) * 3**48, 10**12)
    check(price == PRICE, "final price")
    lo, hi = v.base.ln(Q(2))
    c = Q("0.394553768798")
    check(v.base.ln(price / 2**75)[1] < (192 * c - 75) * lo, "first branch")
    t = v.base.ln(price * R**2 / 2**76)
    check(
        (194 * Q("0.394553768797") - 76) * hi < t[0] and t[1] < (194 * c - 76) * lo,
        "second branch",
    )
    print("Final price", price)
    print("Exact T exponent below 0.394553768798")
    print("PASS")
    if return_counts:
        return direct, products, uncombined
    return data, products, single


if __name__ == "__main__":
    verify()
