"""Check Section 35. All cancellation and price tests use integers or rationals."""

import json
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import cache, lru_cache
from math import comb, gcd
from pathlib import Path

import verify_cross as previous
import verify_last as last
from verify_last import CAP, DEN, ENDPOINTS, R, check, m, n, triples, v

HERE = Path(__file__).parent


def inputs(name):
    return json.loads((HERE / (name + ".json")).read_text())


BASE = 300011
TABLE = {
    "any": 304691,
    "axis": 324963,
    "sum": 566827,
    "mean": 566640,
    "product": 2785208,
    "product-axis": 2999805,
    "negative": 983838,
    "equal": 850741,
    "cube": 1463255,
    "neg-cube": 550731,
}
SHIFT = 509157
EQUAL = 4665406


def rates(k, flag, points, amount):
    check(
        1 <= k <= 64
        and len(points) == len(set(points))
        and all(j >= 0 and h >= 0 and j + h <= k for j, h in points),
        "distinct counts",
    )
    removed = sum(comb(k, j) * comb(k - j, h) for j, h in points)
    affected = {
        (j - r, h - s)
        for j, h in points
        for r, s in ((0, 0), (1, 0), (0, 1))
        if j >= r and h >= s and j + h - r - s < k
    }
    free = 3 ** (k - 1) - sum(comb(k - 1, j) * comb(k - 1 - j, h) for j, h in affected)
    cost = (
        3**k
        - removed
        - 3 * free * Q(BASE, DEN)
        + ((1 + CAP) / 2 if flag else CAP) * (2 + 1 / R) ** k
    )
    check(cost < (3 * (1 - Q(amount, DEN))) ** k, "discount")
    return removed, free


def plane(a, b, c, points):
    # Compute each complex number as (x+iy)/e for integer x,y,e.
    # Find a triple (X,Y,W) with X*Re+Y*Im=W for each point.
    def value(j, h):
        t = j - h
        x, y = ((1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1))[
            t % 8
        ]
        num = a ** (j + h) * 2 ** ((j + h) // 2)
        den = (2 * b) ** j * (2 * c) ** h
        return x * num, y * num, den

    u, v0, d = value(*points[0])
    rows = [value(j, h) for j, h in points]
    for x, y, e in rows[1:]:
        w = u * y - v0 * x
        if w:
            p = d * y - v0 * e
            q = u * e - d * x
            check(all(p * x + q * y == w * e for x, y, e in rows), "common line")
            return not p or not q or abs(p) == abs(q)
    raise ValueError("independent points required")


def catalogue():
    for rule, (k, flag, _) in last.TARIFF.items():
        pts = [
            (j, h)
            for j in range(k + 1)
            for h in range(k - j + 1)
            if last.selected(rule, k - j - h, j, h)
        ]
        print(rule, TABLE[rule], rates(k, flag, pts, TABLE[rule]))
    for t in ((17, 18, 20), (16, 18, 19)):
        rates(54, False, [(i, 18) for i in t], SHIFT)
    # Bound x^4 using the preceding price in the two denominator cases.
    b = 3 * (1 - Q(EQUAL, DEN))
    check(last.PRICE < b**48 and (last.PRICE * R**2) ** 2 < b**97, "equal coefficients")
    out = {}
    for a, b, c, amt, k, pairs in inputs("offsets"):
        check(
            a > 0 and b * c and b <= c and gcd(a, b, c) == 1 and 0 < amt < DEN,
            "normalized triple",
        )
        pts = list(map(tuple, pairs))
        flag = plane(a, b, c, pts)
        score = rates(k, flag, pts, amt)
        if (a, b, c) == (2, 1, 3):
            print("2,1,3", score, flag, amt)
        out[a, b, c] = amt
    check(len(out) == 635, "supplementary lines")
    return out


EXTRA = {}


def credit(a, b, c):
    if not (a and b and c):
        return 0
    if a == b == c:
        return EQUAL
    easy = a in (b, c, 2 * b, 2 * c)
    if a * a == 2 * b * c:
        rule = "product-axis" if easy else "product"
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
        rule = "axis" if easy else "any"
    val = TABLE[rule]
    if -a in (b, c, 2 * b, 2 * c):
        val = max(val, SHIFT)
    d = gcd(a, b, c) * (1 if a > 0 else -1)
    y, z = b // d, c // d
    k = (a // d, y, z) if y < z else (a // d, z, y)
    return max(val, EXTRA.get(k, 0))


def tail(k, groups):
    # k positions before last. Use two 7-bit counts in each mask family
    done = [0] * k
    touch = [0] * k
    marks = []
    n0 = sum(map(len, groups))
    unavoidable = 0
    initial = 0
    for j, masks in enumerate(groups):
        check(len(masks) < 128, "counter width")
        for e in masks:
            i = len(marks)
            p = e & ((1 << k) - 1)
            val = (1 + 128 * int(e == p)) << (n0 + 14 * j)
            marks.append(val)
            if not p:
                unavoidable += val
            else:
                initial |= 1 << i
                done[p.bit_length() - 1] |= 1 << i
                for b in range(k):
                    if p >> b & 1:
                        touch[b] |= 1 << i
    states = {initial + unavoidable: 1}
    for b in range(k):
        nxt = defaultdict(int)
        d = done[b]
        u = touch[b]
        rew = {0: 0}
        for key, c in states.items():
            hit = key & d
            if hit not in rew:
                z = hit
                val = 0
                while z:
                    bit = z & -z
                    val += marks[bit.bit_length() - 1]
                    z -= bit
                rew[hit] = val
            nxt[(key ^ hit) + rew[hit]] += c
            nxt[key & ~u] += c << 26
        states = nxt
    check(sum(states.values()) == ((1 << 26) + 1) ** k, "suffix counts")
    for i, val in states.items():
        if not i:
            continue
        code = i >> n0
        for h in range(k + 1):
            ways = (val >> (h * 26)) & ((1 << 26) - 1)
            if ways:
                yield (
                    h,
                    ways,
                    [
                        (code >> (14 * j) & 127, code >> (14 * j + 7) & 127)
                        for j in range(len(groups))
                    ],
                )


def tracking():
    templ, recipes, entries, _ = inputs("prefix")

    @cache
    def uses(k, i):
        size, masks = templ[i]
        check(size in (-1, k + 1), "size")
        return [(h, ways, pair[0]) for h, ways, pair in tail(k, [masks])]

    @lru_cache(maxsize=32)
    def blocks(i):
        raw = {(p, g, u): (k, x, y) for p, g, u, k, x, y in recipes[i]}
        live = Counter({(0, 0, 0): 1})
        sh = defaultdict(Counter)
        check(all(p <= 23 for p, g, u in raw), "prefix before both final letters")
        for p in range(max(p for p, g, u in raw) + 1):
            nt = Counter()
            for key, mult in live.items():
                _, g, u = key
                if key not in raw:
                    for h, t0 in ((0, 0), (1, 0), (1, 1)):
                        nt[p + 1, g + h, (u + t0) % 4] += mult
                    continue
                k, x, y = raw.pop(key)
                for h, amt, (rep, rep0) in uses(24 - p, k):
                    for (a, b), num in previous.p.counts(g, u, h):
                        p0 = x * a + y * b
                        p1 = x * b - y * a
                        check((p0 + p1) % 2 == 0, "even closure")
                        sh[a, b][
                            p0 * rep, (p0 - p1) // 2 * rep0, (p0 + p1) // 2 * rep0
                        ] += amt * mult * num
            live = nt
        check(not raw, "all masks")
        return sh

    def directions(terms):
        by = defaultdict(list)
        for t, x, y in terms:
            by[x, y].append(int(t, 16))
        sh = defaultdict(Counter)
        for h, ways, profile in tail(24, list(by.values())):
            sums = [
                [sum(z[j] * r[t] for z, r in zip(by, profile)) for j in (0, 1)]
                for t in (0, 1)
            ]
            x, y = sums[0]
            u, v0 = sums[1]
            for (a, b), num in previous.p.counts(0, 0, h):
                sh[a, b][
                    x * a + y * b,
                    (u * (a - b) + v0 * (a + b)) // 2,
                    (u * (a + b) + v0 * (b - a)) // 2,
                ] += ways * num
        return sh

    book = {(j, x, y): k for j, x, y, k in entries}
    roots = {(0, x, y): masks for x, y, masks in inputs("directions")}
    check(book.keys().isdisjoint(roots), "separate directions")

    def details(key, raw, row, void=()):
        if key in book:
            d = gcd(*raw.values())
            if next(raw[t] for t in n if raw[t]) < 0:
                d = -d
            hits = blocks(book[key])
            s = 8192
        elif key in roots:
            hits = directions(roots[key])
            s = d = 1
        else:
            return {}, 0
        loss = {}
        ans = 0
        for (a, b, c), count, _ in ENDPOINTS:
            if a not in hits:
                continue
            tab = hits[a]
            loss[a] = sum(tab.values())
            check(0 < loss[a] <= count, "eligible prefix count")
            if a in void or b in void or c in void:
                continue
            z = row.get(a, 0) * s
            x = row.get(b, 0) * s
            y = row.get(c, 0) * s
            for (i, j, k), v0 in tab.items():
                ans += v0 * credit(z - d * i, x - d * j, y - d * k)
        return loss, ans

    return details


def all_grids(rows, damaged, first=ENDPOINTS):
    across = 0
    hh = {}
    for w, row in rows.items():
        mult = n[w] if first is ENDPOINTS else m[w]
        lost = damaged.get(w, {})
        book = {}
        for (a, b, c), u, _ in ENDPOINTS:
            if a in row and b in row and c in row:
                cr = credit(row[a], row[b], row[c])
                across += mult * (u - lost.get(a, 0)) * cr
                book[a] = cr
        hh[w] = book
    bonus = more = 0
    for (a, b, c), u, _ in first:
        if a not in rows or b not in rows or c not in rows:
            continue
        x, y, z = rows[a], rows[b], rows[c]
        d = damaged.get(a, {})
        e = damaged.get(b, {})
        f = damaged.get(c, {})
        arrow = {t: credit(x[t], y[t], z[t]) for t in x.keys() & y.keys() & z.keys()}
        if not arrow:
            continue
        X, Y, Z = hh[a], hh[b], hh[c]
        M = {}
        leg = []
        for (i, j, k), h, w in ENDPOINTS:
            ha = X.get(i, 0)
            hb = Y.get(i, 0)
            hc = Z.get(i, 0)
            vi = arrow.get(i, 0)
            vj = arrow.get(j, 0)
            vk = arrow.get(k, 0)
            down = vi + vj + vk
            base = ha + hb + hc
            l = d.get(i, 0) + e.get(i, 0) + f.get(i, 0)
            if down > base:
                bonus += u * max(0, h - l) * (down - base)
            if base == 0:
                M[i] = (vi,) * 7
                continue
            # loss if rows subset touching first column must be skipped
            t = max(base, down)
            p = t - base
            q = t - vj - vk
            sm = (ha, hb, ha + hb, hc, ha + hc, hb + hc, base)
            M[i] = tuple(min(p + c1, q) for c1 in sm)
            count = h * (24 - w) // 24 - l
            if count > 0 and down > vi:
                leg.append((i, j, k, count, sm))
        for i, j, k, h, credits in leg:
            m0, m1, m2 = M[i], M[j], M[k]
            opt = max(v - c0 - c1 - c2 for v, c0, c1, c2 in zip(credits, m0, m1, m2))
            if opt > 0:
                more += u * h * opt
    return 3 * (across + bonus + more), 3 * (across + bonus), 3 * more


UNIT = 1 << 27


def shield():
    opts, _ = previous.options()
    tm, rules, entries, _ = inputs("prefix")
    jobs = {(j, x, y): u for j, x, y, u in entries}

    def case(act, weight):
        direct, _, counts = act
        if direct is not None:
            return {z: (weight * v.dot(z, direct), 0) for z in n}
        res = {}
        for z, vals in counts.items():
            # Shift of zero includes every unchanged word.
            best = max(
                [(n[z] + vals[0], 0)]
                + [(cnt, move) for move, cnt in vals.items() if move]
            )
            res[z] = (weight * best[1], n[z] - best[0])
        return res

    @cache
    def blocked(i, t):
        size, ms = tm[i]
        if size == -1:
            return 1, 0
        k = 27 - v.dot(t, t).bit_length()
        return 0, min(
            n[t], n[t] // comb(size, k) * sum(comb(size - e.bit_count(), k) for e in ms)
        )

    def column(j, C, orig):
        total = 0
        if j not in opts:
            return 0
        for t, actions in opts[j].items():
            side = [{}] + [case(act, fac) for act, fac in actions]
            K = {}
            for z in n:
                freq = 0
                rhs = UNIT * C[z][t]
                ref = (j,) + z
                if ref in jobs and z in orig:
                    [row] = rules[jobs[ref]]
                    p, g, u, a, x, y = row
                    check((p, g, u) == (0, 0, 0), "saved input")
                    const, freq = blocked(a, t)
                    if const:
                        raw = orig[z]
                        d = gcd(*raw.values())
                        if next(raw[k] for k in n if raw[k]) < 0:
                            d = -d
                        rhs -= UNIT // 8192 * d * v.dot((x, y), t)
                K[z] = rhs, freq
            for (a, b, c), count, _ in ENDPOINTS:
                u, p = K[a]
                v1, q = K[b]
                w, r = K[c]
                safe = n[t] - p - q - r
                if safe <= 0:
                    continue
                best = count * credit(u, v1, w)
                for option in side[1:]:
                    if not best:
                        break
                    a1, d = option.get(a, (0, 0))
                    b1, e = option.get(b, (0, 0))
                    c1, f = option.get(c, (0, 0))
                    best = min(
                        best,
                        max(0, count - d - e - f) * credit(u - a1, v1 - b1, w - c1),
                    )
                total += best * safe
        return 3 * total

    return column, opts


def all_savings(grid_count=all_grids):
    bases = inputs("pairs730")[0]
    roots = {(0,) + z: a for z, a in v.starting_point()[0].items()}
    stream = tracking()
    column, protected = shield()
    refs = {tuple(t) for row in bases for t in row[:2]}
    _, moves, _ = previous.b.inputs()
    adjustments = {}
    savings = {}
    back = covered = affected = 0
    for j, (ll, rr, dx, dy) in enumerate(bases, 1):
        _, p = roots[tuple(ll)]
        g, q = roots[tuple(rr)]
        d, e = v.table(dx), v.table(dy)
        r, s = v.trim(p, d, e), v.trim(q, e, d)
        A, B = moves.get(j, ({}, {}))
        grid = {}
        extra = 0
        lost = {}
        void = protected.get(j, {})
        side = {}
        original = {}
        for w in n:
            key = (j,) + w
            dl = d.get(w, v.ZERO)
            raw = {
                t: r[w] * s[t] - v.dot(dl, t) - v.dot(e.get(t, v.ZERO), w) for t in n
            }
            if key in refs:
                roots[key] = v.times(r[w], g, dl), raw
                raw = {}
            else:
                original[w] = raw
            left = A.get(w, v.ZERO)
            after = {
                t: raw.get(t, 0) - v.dot(left, t) - v.dot(B.get(t, v.ZERO), w)
                for t in n
            }
            if void:
                side[w] = {t: after[t] for t in void}
            if key not in refs:
                lost[w], gift = stream(key, raw, after, void)
                extra += 3 * n[w] * gift
            row = {t: z for t, z in after.items() if z and t not in void}
            if row:
                grid[w] = row
        total, _, trial = grid_count(grid, lost)
        alt = column(j, side, original)
        savings[j] = (total + extra) // DEN + alt // DEN
        back += trial
        covered += alt
        affected += extra
        if j % 100 == 0:
            print(j, "products", flush=True)
    for ref in refs:
        raw = roots[ref][1]
        loss, gift = stream(ref, raw, raw)
        adjustments[ref] = (
            3
            * (
                gift
                + sum(
                    (c - loss.get(a[0], 0)) * credit(*(raw[t] for t in a))
                    for a, c, _ in ENDPOINTS
                )
            )
            // DEN
        )
    outside = {z: roots[(0,) + z][1] for z in m if (0,) + z not in refs}
    sup = {}
    extra = 0
    for k, row in outside.items():
        sup[k], gift = stream((0,) + k, row, row)
        extra += m[k] * 3 * gift
    total, base, previous_site = grid_count(outside, sup, triples(23, m))
    print("Outside", base, previous_site, extra)
    print("Second site, changed rows and separate columns", back, affected, covered)
    print("Product and state savings", sum(savings.values()), sum(adjustments.values()))
    return Q(total + extra, DEN), savings, adjustments


GOAL = 2658030000
PRICE = Q(704773324076844942755980228803467389930311, 11059256569000000000)


def verify():
    # Recheck Section 34 for the equal-coefficient estimate. Restart
    # the allocation with the underlying Section 33 tables.
    data, prefixes = last.verify()
    EXTRA.update(catalogue())
    direct, products, single = all_savings()
    check(direct == Q(9977703962905781922791423571, DEN), "outside count")
    check(set(single) == set(data[1]) and len(products) == 730, "coverage")
    for ref in single:
        single[ref] += prefixes.get(ref, 0)
    families = inputs("remaining")
    check(
        v.ints(families) and list(map(len, families)) == [29, 43, 40, 43, 48, 1],
        "test sizes",
    )
    table, values, lower = previous.p.strengthen(
        previous.deduct(data, products), single
    )
    previous.w.verify_tests(table, values, lower, families, GOAL)
    price = previous.PRICE - direct - Q((GOAL - previous.GOAL) * 3**48, 10**12)
    check(price == PRICE, "total")
    lo, hi = v.base.ln(Q(2))
    c = Q("0.394553781424")
    check(v.base.ln(price / 2**75)[1] < (192 * c - 75) * lo, "first branch")
    t = v.base.ln(price * R**2 / 2**76)
    check(
        (194 * Q("0.394553781423") - 76) * hi < t[0] and t[1] < (194 * c - 76) * lo,
        "second branch",
    )
    print("Final price", price)
    print("Exact T exponent below 0.394553781424")
    print("PASS")


if __name__ == "__main__":
    verify()
