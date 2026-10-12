#!/usr/bin/env python3
"""Round 30 route 06: exact checks of Lemma B1, Proposition B3 and Theorem C1 (steps 1, 2, 4) of
attacks/round30-structure/06-log-enlargement.md on random and structured examples.
  B1: h/varpi = sum (tau-1)/varpi 1_A - i varpi c/2 for random phased exact 2-covers (two random
      flat partitions of F_2^n, i.e. grids), exact Gaussian-integer arithmetic.
  B3: the colouring identity for 1_U; the hyperoval 2-cover of F_2^{2d} (d = 2, 3): pairwise
      intersections are single points, multiplicity 0 or 2, U = disjoint union of 2^d flats.
  C1: random stabilizer families of multiplicity <= MU: atoms = signature classes, the count
      4^|T| per T, and the inclusion-exclusion formula for every atom, pointwise.
Usage: r30_06_check.py N TRIALS MU SEED
"""
import itertools
import random
import sys


def span(vs, a=0):
    S = {a}
    for v in vs:
        S |= {s ^ v for s in S}
    return S


def rand_phase(rnd, n):
    lam, lc = rnd.randrange(1 << n), rnd.randrange(2)
    Q = [(i, j) for i in range(n) for j in range(i, n) if rnd.random() < 0.4]
    kap = 1j ** rnd.randrange(4)
    def tau(x):
        l = (bin(x & lam).count("1") + lc) & 1
        q = sum((x >> i) & (x >> j) & 1 for i, j in Q) & 1
        return kap * (1j ** l) * (-1) ** q
    return tau


def partition(rnd, n, S, depth):
    """random decision-tree-like partition of the flat S into flats."""
    if depth == 0 or len(S) == 1 or rnd.random() < 0.3:
        return [S]
    v = rnd.randrange(1, 1 << n)
    P0 = {x for x in S if bin(x & v).count("1") % 2 == 0}
    if not P0 or P0 == S:
        return [S]
    return partition(rnd, n, P0, depth - 1) + partition(rnd, n, S - P0, depth - 1)


def check_B1(rnd, n):
    full = set(range(1 << n))
    pieces = partition(rnd, n, full, 4) + partition(rnd, n, full, 4)
    st = [(A, rand_phase(rnd, n)) for A in pieces]
    w = 1 + 1j
    for x in range(1 << n):
        h = sum(t(x) for A, t in st if x in A)
        c = sum(1 for A, t in st if x in A)
        assert c == 2
        rhs = sum((t(x) - 1) / w for A, t in st if x in A) - 1j * w * (c // 2)
        assert abs(h / w - rhs) < 1e-9
        for A, t in st:
            if x in A:
                z = (t(x) - 1) / w
                assert abs(z.real - round(z.real)) + abs(z.imag - round(z.imag)) < 1e-9
    return pieces


def check_B3(rnd, n, pieces, trials=5):
    """exact 2-cover: verify the colouring identity for 1_U for random X; return |E|."""
    K = len(pieces)
    cells = {}
    for l, l2 in itertools.combinations(range(K), 2):
        C = pieces[l] & pieces[l2]
        if C:
            assert len(span([p ^ min(C) for p in C], min(C))) == len(C)  # a flat
            cells[(l, l2)] = C
    U = set().union(*pieces)
    for _ in range(trials):
        X = {l for l in range(K) if rnd.random() < 0.5}
        for x in range(1 << n):
            v = sum(1 for l in X if x in pieces[l])
            v -= sum(1 for (l, l2), C in cells.items() if l in X and l2 in X and x in C)
            v += sum(1 for (l, l2), C in cells.items() if l not in X and l2 not in X and x in C)
            assert v == (1 if x in U else 0)
    return len(cells)


def hyperoval(d):
    poly = {2: 0b111, 3: 0b1011}[d]
    q = 1 << d
    pts = lambda x, y: x | (y << d)  # noqa: E731
    pieces = [{pts(gf_mul(t, y, d, poly) ^ gf_mul(t, t, d, poly), y) for y in range(q)}
              for t in range(q)] + [{pts(x, 0) for x in range(q)}]
    n = 2 * d
    for A in pieces:
        assert len(span([p ^ min(A) for p in A], min(A))) == len(A)
    for A, B in itertools.combinations(pieces, 2):
        assert len(A & B) == 1
    mult = [sum(1 for A in pieces if x in A) for x in range(1 << n)]
    assert set(mult) <= {0, 2}
    U = {x for x in range(1 << n) if mult[x] == 2}
    cols = [{p for p in U if p >> d == y} for y in range(q)]
    for Cy in cols:
        assert len(span([p ^ min(Cy) for p in Cy], min(Cy))) == len(Cy)  # each column part a flat
    return n, pieces, len(cols)


def check_C1(rnd, n, M, mu):
    fam, cnt = [], [0] * (1 << n)
    while len(fam) < M:
        d = rnd.randrange(1, n)
        A = span([rnd.randrange(1, 1 << n) for _ in range(d)], rnd.randrange(1 << n))
        if all(cnt[x] < mu for x in A):
            fam.append((A, rand_phase(rnd, n)))
            for x in A:
                cnt[x] += 1
    key = lambda z: (round(z.real), round(z.imag))  # noqa: E731
    sig = {}
    for x in range(1 << n):
        s = tuple(key(t(x)) if x in A else None for A, t in fam)
        if any(v is not None for v in s):
            sig.setdefault(s, set()).add(x)
    inter = {}
    for k in range(1, mu + 1):
        for T in itertools.combinations(range(M), k):
            S = set.intersection(*[fam[l][0] for l in T])
            if S:
                inter[T] = S
    per_T = {}
    for s, a in sig.items():
        T = tuple(l for l in range(M) if s[l] is not None)
        per_T[T] = per_T.get(T, 0) + 1
        for x in range(1 << n):
            v = 0
            for T2, S in inter.items():
                if set(T) <= set(T2) and x in S and all(key(fam[l][1](x)) == s[l] for l in T):
                    v += (-1) ** (len(T2) - len(T))
            assert v == (1 if x in a else 0)
    assert all(c <= 4 ** len(T) for T, c in per_T.items())
    bound = sum((4 * (n // 2) + 5) ** len(T2) - 1 for T2 in inter)
    return len(sig), len(inter), bound


def main(argv):
    n, trials, mu, seed = (int(a) for a in argv)
    rnd = random.Random(seed)
    for _ in range(trials):
        pieces = check_B1(rnd, n)
        e = check_B3(rnd, n, pieces)
    print("B1, B3: %d random phased grid 2-covers on %d bits verified (last: K=%d, |E|=%d)"
          % (trials, n, len(pieces), e))
    for d in (2, 3):
        nn, pieces, cols = hyperoval(d)
        e = check_B3(rnd, nn, pieces, 3)
        print("hyperoval d=%d: K=%d pieces on %d bits, |E|=%d (complete graph), U = %d flats"
              % (d, len(pieces), nn, e, cols))
    for _ in range(trials):
        atoms, N, bound = check_C1(rnd, n, 8, mu)
    print("C1: %d random families (M=8, mu<=%d) on %d bits: atoms and inclusion-exclusion verified"
          " (last: %d atoms, N=%d, state bound %d)" % (trials, mu, n, atoms, N, bound))


def gf_mul(a, b, d, poly):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> d:
            a ^= poly
    return r


if __name__ == "__main__":
    main(sys.argv[1:])
