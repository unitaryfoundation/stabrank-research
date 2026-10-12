"""Round 29 route 24 (referee of S0184): exhaustive check of the configuration lemma.
For every multiset {A1,A2,A3} of nonempty affine flats of F_2^n with no private point
(each A_j inside the union of the other two), check it is (c) all equal, (b') two equal and
the third strictly inside, (H) one flat the disjoint union of the other two (complementary
hyperplanes), or (Delta) three of the four cosets of a subspace D in a (dim D + 2)-flat.
Usage: uv run --with numpy python scripts/r29_24_flats.py N"""
import itertools
import sys

n = int(sys.argv[1])
pts = range(1 << n)


def all_flats():
    fl = set()
    for k in range(n + 1):
        for dirs in itertools.combinations(range(1, 1 << n), k):
            span = {0}
            for d in dirs:
                span |= {y ^ d for y in span}
            if len(span) != (1 << k):
                continue
            for x0 in pts:
                fl.add(sum(1 << (x0 ^ y) for y in span))
    return sorted(fl)


def dirset(mask):
    P = [x for x in pts if (mask >> x) & 1]
    return frozenset(P[0] ^ y for y in P)


def shape(a, b, c):
    if a == b == c:
        return "c"
    for p, q, r in ((a, b, c), (b, c, a), (c, a, b)):
        if p == q and (r & p) == r and r != p:
            return "b'"
    for p, q, r in ((a, b, c), (b, c, a), (c, a, b)):
        if q == (p | r) and (p & r) == 0 and bin(p).count("1") == bin(r).count("1"):
            return "H"
    s = {bin(m).count("1") for m in (a, b, c)}
    C = [a & b, a & c, b & c]
    if len(s) == 1 and (a & b & c) == 0:
        sz = bin(a).count("1")
        if all(2 * bin(x).count("1") == sz for x in C) and len({dirset(x) for x in C}) == 1:
            return "Delta"
    return None


F = all_flats()
print("n=%d flats=%d" % (n, len(F)))
counts, bad = {}, 0
for a, b, c in itertools.combinations_with_replacement(F, 3):
    if (a & ~(b | c)) or (b & ~(a | c)) or (c & ~(a | b)):
        continue
    sh = shape(a, b, c)
    counts[sh] = counts.get(sh, 0) + 1
    if sh is None:
        bad += 1
        if bad <= 5:
            print("UNCLASSIFIED", bin(a), bin(b), bin(c))
print("no-private-point triples by shape:", counts, " unclassified:", bad)
