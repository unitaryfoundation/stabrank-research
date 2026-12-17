"""Check Sections 20 to 23 from the word tables, using only integers and rationals."""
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


def capped(price, low="0.3945672618478", high="0.3945672618480"):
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
    check(Q(low) < a < b < Q(high),
          "capped bound")
    print(marked, "fixed-end terms, exponent below", high)


def flag_test(feedback=False):
    # Pivots are the last nonzero coordinates. List all 256 profiles,
    # counting reduced bases with a given profile by their free bits.
    flag = [0, 3, 3, 3, 2, 2, 1, 0, 0]
    F = [0, 0, 2, 5, 4, 4, 5, 4]
    T = [0, 0, 39, 165, 165, 165, 165, 165]

    def profiles(L):
        rows = Counter()
        for I in range(256):
            piv = [b for b in range(8) if I >> b & 1]
            dim = len(piv)
            c = 1 << sum(b-j for j, b in enumerate(piv))
            size = sum(L[b] << j for j, b in enumerate(piv))
            k = next(i for i, a in enumerate(flag)
                     if dim <= i+a and I % (1 << a) == (1 << a)-1)
            rows[k, size] += c
        check(sum(rows.values()) == 417199, "all subspaces")
        return rows

    log2lo = base.ln(Q(2))[0]

    def exp_lo(x):
        check(0 <= x < 24, "range for positive series")
        # Terms of exp(x) through order 96, rounded down at each step.
        unit = 1 << 104
        term = total = unit
        for j in range(1, 97):
            term = term*x.numerator // (j*x.denominator)
            total += term
        return Q(total, unit)

    def passes(C, b, L, n0, alpha, r):
        N = sum(v << i for i, v in enumerate(L))
        check(N == n0, "batch size")
        # Round each summand up on a dyadic grid.
        unit = 1 << 88
        z = sum(1+int(c*unit*r**k / exp_lo((C-b)*(N-size)*log2lo))
                for (k, size), c in profiles(L).items())
        x = N*alpha*base.ln(1/r)[1]
        check(0 < x < 6, "extrapolation parameter")
        # Truncating exp(x) after term 64 leaves less than one last term.
        t = s = Q(1)
        for j in range(1, 65):
            t *= x/j
            s += t
        check(z*(s+t) < unit, "strict improvement at a flag")

    if feedback:
        # Section 29 uses the already established Section 28 T bound.
        C, a, w, f, t = map(Q, (".39513629", ".15736430", ".849372",
                                 ".006709653", ".000178091"))
        T = [0, 0, 38, 162, 163, 162, 163, 162]
        check(6*a+8*f+12*t>1, "total multiplicity")
        check(base.ln(1+2*w)[1]/4+a*base.ln(1/w)[1]<C*log2lo, "axis")
        passes(C, Q(".37330655"), F, 1072, f, Q(".502081"))
        passes(C, Q(".394556967152"), T, 40408, t, Q(".501661"))
        q1=Q("1.31506699")
        check(C*base.ln(Q(2))[1]<base.ln(q1)[0], "control price")
        print("Symmetric bound via flags",float(C))
        return q1

    for C, a, w, f, r, t, v in (
            map(Q, (".39521166", ".15768985", ".85413", ".00673262",
                    ".504757", "0", "0")),
            map(Q, (".39513749", ".15736939", ".849446", ".006710022",
                    ".502124", ".000175294", ".502114"))):
        check(6*a+8*f+12*t > 1, "total multiplicity")
        check(base.ln(1+2*w)[1]/4+a*base.ln(1/w)[1] < C*log2lo, "axis")
        passes(C, Q(".37330655"), F, 1072, f, r)
        if t:
            passes(C, Q(".394567261848"), T, 41076, t, v)
        print("Symmetric bound via flags", float(C))

    q1 = Q("1.31506809")
    check(Q(".39513749")*base.ln(Q(2))[1] < base.ln(q1)[0], "new price")
    return q1


PATCHES = (
    ((32, 0), (24, -24), """
        0000db0 0003181 000c186 000c660 0030061 003600c 0060318 00c0066
        00c0c01 01803c0 0300019 0301806 0603600 066c000 0c00007 0c01818
        0c18300 0d86000 100060c 1006030 1019800 11e0000 16000c0"""),
    ((0, -8), (24, -12), """
        00018cd 0006619 000c360 001b00c 0030319 0030c06 0066181 00c0c30
        00d80c0 01806c1 0183003 0300198 030c007 0318031 0360301 0606061
        06c000c 0c00037 0c01b00 0c0cc01 0c300c1 1000336 10018f0 1003780
        10060c6 1018183 1036030 1060063 118006c 11bc000 1306c00 1601803
        1618600 180060d 1863000 1c0c018 1d80180"""))


def extra_masks(rows, states):
    # The outer pair labels are in units of 1/16. Mask directions
    # are in units of 1/32. Count all hits using finite differences.
    in_use = {tuple(c[:2]) for row in rows for c in row[:2]}
    total = 0
    for label, direction, text in PATCHES:
        check(label not in in_use, "unused first-block label")
        masks = [int(t, 16) for t in text.split()]
        rate = (0, 1, q)[base.kind(direction)]
        cost = 0
        for mask in masks:
            check(0 < mask < 1 << 25, "mask range")
            keep = [j for j in range(25) if not (mask >> j & 1)]
            check(keep and all((i-j) % 2 for i, j in zip(keep, keep[1:])),
                  "alternating signs after deletion")
            cost += rate*base.branch_cost(len(keep))

        gains = {}
        for s in range(26):
            # Fix one s-subset as the exact set of A positions.
            h = 25-s
            # At fixed weight h, the only labels have squared modulus 2^(26-h).
            row = [(w, c//comb(25, s)) for w, c in n.items()
                   if dot(w,w) == 1 << (26-h)]
            check(sum(c for w,c in row) == 1 << h, "fixed-weight multiplicities")
            r = states[label][1]
            values = [sum(c for w,c in row if r[w] == t*dot(w, direction))
                      for t in range(len(masks)+1)]
            if max(values) != min(values):
                diff = [0]
                while len(values) > 1:
                    values = [b-a for a,b in zip(values, values[1:])]
                    diff.append(values[0])
                gains[s] = diff

        def visit(first, union, k):
            v = 0
            for j in range(first, len(masks)):
                u = union | masks[j]
                l = u.bit_count()
                if l > max(gains):
                    continue
                v += sum(comb(25-l,s-l)*d[k] for s,d in gains.items() if s>=l)
                v += visit(j+1,u,k+1)
            return v

        more = visit(0, 0, 1)
        expected = {(32,0): (23, 3399510400, 4577046752, 4009486975),
                    (0,-8): (37, 2205220864, 3258896816, 2078722113)}
        check((len(masks), m[label], more, cost/rate) == expected[label],
              "mask savings")
        print(label, len(masks), "masks add", more, "zeros at price", cost)
        total += m[label]*(more-cost)
    return total


def verify():
    global q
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
    q = flag_test()
    states, full = starting_point()
    ticks = pairs(data, m, states)
    upper = full - Q(ticks*3**48, TICKS)
    print("Savings with the new control price", ticks)
    check(ticks == 2330740711, "flag savings")
    capped(upper, "0.3945672486258", "0.3945672486259")
    upper -= extra_masks(data, states)
    check(upper == Q(63937396866779374871052847036730329, TICKS),
          "two unused labels")
    capped(upper, "0.3945668852107", "0.3945668852108")
    print("PASS")


if __name__ == "__main__":
    verify()
