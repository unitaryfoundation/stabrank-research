"""Check Sections 20 and 21 from the word tables, using only integers and rationals."""
from collections import Counter
from fractions import Fraction as Q
import json
from math import comb, log2
from pathlib import Path

try:
    import verify_exact as base
except ModuleNotFoundError:
    import verify as base

check = base.check
ZERO = (0, 0)
h = base.branch_cost(25)
q = Q(13151424, 10**7)
TICKS = 10**12


def norm(u):
    return h * (0, 1, q)[base.kind(u)]


def dot(u, v):
    return u[0]*v[0] + u[1]*v[1]


def times(a, u, v):
    return (a*u[0]+v[0], a*u[1]+v[1])


def counts(k):
    words = base.grouped_words(k, [[comb(k, j)] for j in range(k+1)])
    return {w: v[0] for w, v in words.items()}


m, n = counts(23), counts(25)


def starting_point():
    f = {z: base.rule32(23, z) for z in m}
    g = {w: base.rule32(25, w) for w in n}
    fixed = base.branch_cost(48) + base.branch_cost(23)*sum(
        n[w]*(0, 1, q)[base.kind(g[w])] for w in n)
    states = {}
    full = fixed
    for z in m:
        x, y = z
        r = {w: 512-x*(u-v)-y*(u+v)-dot(f[z], w)-dot(z, g[w])
             for w in n for u, v in (w,)}
        states[z] = f[z], r
        full += m[z] * (norm(f[z]) + sum(n[w] for w in n if r[w]))
    check(full == 62100497942464676189443 + q*1540529742949037530176,
          "unmasked price")
    return states, full


def table(rows):
    d = {}
    for a, b, c, e in rows:
        k = (a, b)
        check(k in n and k not in d and (c, e) != ZERO, "change on a label")
        d[k] = c, e
    return d


def trim(r, d, e):
    return {w: r[w] if w in d or any(dot(w, y) for y in e.values()) else 0
            for w in n}


def pairs(rows, multiplicities, states, depth=1):
    # Entries in r are scaled by D, entries in f by D/16.
    # The data in a pair use D^2/16. The next call uses D^2 in place of D.
    used = Counter()
    total = 0
    for left, right, dx, dy, sub in rows:
        z, i = tuple(left[:2]), left[2]
        t, j = tuple(right[:2]), right[2]
        check(i > 0 and j > 0 and z in states and t in states, "nonempty groups")
        used[z] += i
        used[t] += j
        d, e = table(dx), table(dy)
        f, raw_r = states[z]
        g, raw_s = states[t]
        r, s = trim(raw_r, d, e), trim(raw_s, e, d)
        a = norm(f) + sum(n[w] for w in n if r[w])
        b = norm(g) + sum(n[v] for v in n if s[v])

        joint = norm(f)*norm(g) + sum(
            n[v]*norm(times(s[v], f, e.get(v, ZERO))) for v in n)
        children = {}
        for w in n:
            u = times(r[w], g, d.get(w, ZERO))
            y = {v: r[w]*s[v]-dot(d.get(w, ZERO), v)-dot(e.get(v, ZERO), w)
                 for v in n}
            children[w] = u, y
            joint += n[w]*(norm(u) + sum(n[v] for v in n if y[v]))
        if sub:
            check(depth == 1, "two levels")
            joint -= Q(pairs(sub, n, children, 2) * 3**50, TICKS)
        check(0 < joint < a*b, "positive saving")
        gain = (1-Q(joint)/(a*b))*min(i*a, j*b)
        total += int(gain*TICKS/3**(48 if depth == 1 else 50))
    check(all(used[w] <= multiplicities[w] for w in used), "disjoint words")
    return total


def ints(x):
    return type(x) is int or type(x) is list and all(ints(y) for y in x)


def capped(price):
    # Directions on the first (23-site) path depend only on the second word.
    total = sum(n[w] for w in n if base.kind(base.rule32(25, w)) == 2)
    check(total == 171370725760, "general first-path directions")
    free, fixed = 1, 0
    for _ in range(23):
        free, fixed = 2*free+fixed, free+fixed
    check(free+fixed == base.branch_cost(23) and fixed == 1836311903, "fixed end")
    marked = fixed*total
    check(marked == 314690103538836721280, "absorbed controls")
    # x^192 <= price - q*marked + q*marked/x. Enclose the unique root
    # by rational bisection, then bound log2 using the base verifier.
    lo, hi = Q(1), Q(2)
    for _ in range(46):
        mid = (lo+hi)/2
        if mid**192 > price-q*marked+q*marked/mid:
            hi = mid
        else:
            lo = mid
    ll, lh = base.ln(Q(2))
    a, b = base.ln(lo)[0]/lh, base.ln(hi)[1]/ll
    check(Q(3945672618478, 10**13) < a < b < Q(3945672618480, 10**13),
          "capped bound")
    print(marked, "fixed-end terms, exponent below 0.394567261848")


def verify():
    data = json.loads(Path(__file__).with_name("nested.json").read_text())
    check(ints(data), "integer data")
    states, full = starting_point()
    ticks = pairs(data, m, states)
    upper = full - Q(ticks*3**48, TICKS)
    print(len(data), "outer pairs and", sum(len(d[-1]) for d in data), "inner pairs")
    print("Savings in units of 3^48/10^12", ticks)
    print("Exponent for display", log2(upper)/192)
    check(ticks == 2330697335, "savings")
    c = Q(394578909, 10**9)
    check(base.ln(upper/2**75)[1] < (192*c-75)*base.ln(Q(2))[0],
          "upper exponent")
    capped(upper)
    print("PASS")


if __name__ == "__main__":
    verify()
