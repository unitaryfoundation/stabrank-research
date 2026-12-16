"""Check the last-site cancellation and its use on pairs of paths."""

import json
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from math import comb
from pathlib import Path

import verify_cross as previous
from verify_cross import G, R, check, m, n, v

HERE = Path(__file__).parent
DEN = 10**9
CAP = Q(131506699, G)
# Saving per literal, in billionths. The flag is 1 for a fourth-root control.
TARIFF = {
    "any": (61, 0, 300011),
    "axis": (58, 1, 320057),
    "sum": (52, 0, 561523),
    "mean": (53, 0, 561335),
    "equal": (51, 1, 845507),
    "product": (38, 0, 2779173),
    "product-axis": (36, 1, 2993497),
    "negative": (51, 0, 978705),
    "cube": (46, 0, 1457920),
    "neg-cube": (58, 0, 545951),
}


def selected(rule, a, b, c):
    if rule in ("any", "axis"):
        t = (a + b + c) // 3
        return (a, b, c) in ((t + 1, t, t), (t, t + 1, t))
    if rule in ("sum", "mean"):
        return max(a, b, c) - min(a, b, c) == 1
    if rule == "equal":
        return b + c == 34 and b % 4 in (1, 2)
    if rule in ("product", "product-axis"):
        return b - c in (0, 1)
    if rule == "negative":
        return b - c in (0, 1) and b % 2 == 0
    if rule == "cube":
        return 3 * b + c in (61, 62)
    check(rule == "neg-cube", "rule")
    return 3 * b + c in (77, 78) and b % 2 == 0


def rates():
    for rule, (copies, axis, u) in TARIFF.items():
        hits = sum(
            comb(copies, b) * comb(copies - b, c)
            for b in range(copies + 1)
            for c in range(copies - b + 1)
            if selected(rule, copies - b - c, b, c)
        )
        control = (1 + CAP) / 2 if axis else CAP
        cost = 3**copies - hits + control * (2 + 1 / R) ** copies
        check(cost < (3 * (1 - Q(u, DEN))) ** copies, rule)
        print(rule, copies, hits, u)


def credit(a, b, c):
    # Interchanging b,c conjugates both normalized word multipliers.
    if not a or not b or not c:
        return 0
    axis = a in (b, c, 2 * b, 2 * c)
    if a * a == 2 * b * c:
        rule = "product-axis" if axis else "product"
    elif a * a * b == -2 * c**3 or a * a * c == -2 * b**3:
        rule = "cube"
    elif a * a == -2 * b * c:
        rule = "negative"
    elif abs(b) == abs(c):
        rule = "equal"
    elif a == b + c:
        rule = "sum"
    elif a * (b + c) == 2 * b * c:
        rule = "mean"
    elif a * a * b == 2 * c**3 or a * a * c == 2 * b**3:
        rule = "neg-cube"
    else:
        rule = "axis" if axis else "any"
    return TARIFF[rule][2]


def triples(length, counts):
    # The key is the label of the word completed by A.
    freq = Counter()
    rows = []
    for (x, y), total in counts.items():
        k = length + 2 - (x * x + y * y).bit_length()
        check(0 <= k <= length, "letter count")
        ways, rem = divmod(total * (length - k), length)
        check(rem == 0, "prefix count")
        if not ways:
            continue
        check(not (x - y) % 2, "integral labels")
        labels = ((x, y), ((x - y) // 2, (x + y) // 2), ((x + y) // 2, (y - x) // 2))
        rows.append((labels, ways, k))
        for t in labels:
            freq[t] += ways
    check(freq == counts, "last-letter partition")
    return rows


def inputs(name):
    return json.loads((HERE / (name + ".json")).read_text())


GOAL = 2650720000
PRICE = Q(22024807395622862350110166213537192258137, 345601767781250000)
ENDPOINTS = triples(25, n)


def active():
    templates, rules, entries, _ = inputs("prefix")

    def count(rule):
        live = Counter({(0, 0, 0): 1})
        raw = {(p, g, u): k for p, g, u, k, x, y in rule}
        losses = Counter()
        for p in range(max(p for p, g, u in raw) + 1):
            nxt = Counter()
            for key, q in live.items():
                _, g, u = key
                if key not in raw:
                    for c, d in ((0, 0), (1, 0), (1, 1)):
                        nxt[p + 1, g + c, (u + d) % 4] += q
                    continue
                t = raw.pop(key)
                size, masks = templates[t]
                k = 24 - p
                check(size in (-1, k + 1), "suffix")
                U = damaged(k, tuple(masks))
                for h, z in enumerate(U):
                    for w, c in previous.p.counts(g, u, h):
                        losses[w] += c * q * z
            live = nxt
        check(not raw, "all prefixes")
        return losses

    @cache
    def damaged(k, masks):
        sizes = Counter((t & ((1 << k) - 1)).bit_count() for t in masks)
        return tuple(
            min(comb(k, h), sum(m * comb(k - s, h) for s, m in sizes.items()))
            for h in range(k + 1)
        )

    affected = [count(u) for u in rules]
    db = {(j, x, y): affected[k] for j, x, y, k in entries}
    for x, y, masks in inputs("directions"):
        nbad = damaged(24, tuple(int(e, 16) for e, a, b in masks))
        z = (0, x, y)
        check(z not in db, "disjoint masks")
        db[z] = {a: c * nbad[h] // comb(24, h) for (a, b, d), c, h in ENDPOINTS}
    caps = {z: u for (z, _, _), u, h in ENDPOINTS}
    check(
        all(caps[t] >= i >= 0 for row in db.values() for t, i in row.items() if i),
        "prefix cap",
    )
    return db


def gain_single(row, lost):
    return (
        3
        * sum(
            (c - lost.get(a[0], 0)) * credit(*(row[t] for t in a))
            for a, c, _ in ENDPOINTS
        )
        // DEN
    )


def all_grids(rows, damaged, first=ENDPOINTS, counts=n):
    across = 0
    for w, row in rows.items():
        mult = counts[w]
        lost = damaged.get(w, {})
        for (a, b, c), u, _ in ENDPOINTS:
            if a in row and b in row and c in row:
                across += mult * (u - lost.get(a, 0)) * credit(row[a], row[b], row[c])
    bonus = 0
    for (a, b, c), u, _ in first:
        if a not in rows or b not in rows or c not in rows:
            continue
        x, y, z = rows[a], rows[b], rows[c]
        d = damaged.get(a, {})
        e = damaged.get(b, {})
        f = damaged.get(c, {})
        arrow = {t: credit(x[t], y[t], z[t]) for t in x.keys() & y.keys() & z.keys()}
        for (i, j, k), h, _ in ENDPOINTS:
            down = arrow.get(i, 0) + arrow.get(j, 0) + arrow.get(k, 0)
            if not down:
                continue
            baseline = sum(credit(p.get(i), p.get(j), p.get(k)) for p in (x, y, z))
            if down > baseline:
                safe = max(0, h - d.get(i, 0) - e.get(i, 0) - f.get(i, 0))
                bonus += u * safe * (down - baseline)
    return 3 * across, 3 * bonus


def all_savings():
    bases = inputs("pairs730")[0]
    states = {(0,) + z: a for z, a in v.starting_point()[0].items()}
    jobs = active()
    refs = {tuple(t) for row in bases for t in row[:2]}
    protected = {j: {(x, y) for x, y, actions in rec} for j, rec in inputs("cross")[2]}
    _, moves, _ = previous.b.inputs()
    savings = {}
    for j, (ll, rr, dx, dy) in enumerate(bases, 1):
        _, p = states[tuple(ll)]
        g, q = states[tuple(rr)]
        d, e = v.table(dx), v.table(dy)
        r, s = v.trim(p, d, e), v.trim(q, e, d)
        add_left, add_right = moves.get(j, ({}, {}))
        grid = {}
        unsafe = {}
        for w in n:
            key = (j,) + w
            dl = d.get(w, v.ZERO)
            row = {
                t: r[w] * s[t] - v.dot(dl, t) - v.dot(e.get(t, v.ZERO), w) for t in n
            }
            if key in refs:
                # The entire child stays together. The changes of Section 31
                # still write their own coefficients outside the child.
                states[key] = v.times(r[w], g, dl), row
                row = {}
            elif key in jobs:
                unsafe[w] = jobs[key]
            a = add_left.get(w, v.ZERO)
            values = {}
            for t in n:
                if t in protected.get(j, {}):
                    continue
                value = row.get(t, 0) - v.dot(a, t) - v.dot(add_right.get(t, v.ZERO), w)
                if value:
                    values[t] = value
            if values:
                grid[w] = values
        savings[j] = sum(all_grids(grid, unsafe)) // DEN
        if j % 100 == 0:
            print(j, "products counted", flush=True)
    single = {key: gain_single(states[key][1], jobs.get(key, {})) for key in refs}
    check(len(single) == 498 and len(savings) == 730, "coverage")
    outside = {z: states[(0,) + z][1] for z in m if (0,) + z not in refs}
    losses = {z: jobs[(0,) + z] for z in outside if (0,) + z in jobs}
    a, b = all_grids(outside, losses, triples(23, m), m)
    check(
        a == 7190789175157492379886000000 and b == 1515218879587661835838308864,
        "direct savings",
    )
    print("Direct", a, b)
    print("Product sums", sum(savings.values()), sum(single.values()))
    return Q(a + b, DEN), savings, single


def verify():
    # The preceding check returns its 730 inequalities and 498 state bounds.
    data, prefixes = previous.verify()
    rates()
    direct, products, single = all_savings()
    check(set(single) == set(data[1]), "all reserved states")
    # Each reserved state can keep its previous *prefix* saving while
    # receiving a new saving on its untouched literals. Other lower bounds
    # for that state remain alternatives, so strengthen takes the maximum.
    for key in single:
        single[key] += prefixes.get(key, 0)
    adjusted = previous.deduct(data, products)
    table, values, lower = previous.p.strengthen(adjusted, single)
    tests = inputs("last")
    check(v.ints(tests) and [len(g) for g in tests] == [30, 40, 41, 1], "multipliers")
    previous.w.verify_tests(table, values, lower, tests, GOAL)
    price = previous.PRICE - direct - Q((GOAL - previous.GOAL) * 3**48, 10**12)
    check(price == PRICE, "new total")
    lo, hi = v.base.ln(Q(2))
    # Both possible denominators of the normalized price are covered.
    rate = Q("0.394553997863")
    first = v.base.ln(price / 2**75)
    second = v.base.ln(price * R**2 / 2**76)
    check(first[1] < (192 * rate - 75) * lo, "x >= r")
    check(
        (194 * Q("0.394553997862") - 76) * hi < second[0]
        and second[1] < (194 * rate - 76) * lo,
        "x <= r",
    )
    print("Total", price)
    print("Exact T exponent below 0.394553997863")
    print("PASS")
    return data, prefixes


if __name__ == "__main__":
    verify()
