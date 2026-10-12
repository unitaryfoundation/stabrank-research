#!/usr/bin/env python3
"""Round 30 route 14 (referee of route 06): independent tools for Theorem C1 / card S1722.
States are int arrays over F_2^n with entries -1 (off support) or 0..3 (exponent of i).
  flat_basis(S)      x0 and an xor basis of a point set, or None if S is not a flat.
  clifford_parts     z = z0 + lam + 2 q (mod 4) on a flat, lam, q F_2-valued (point dicts).
  anf(tt, d)         algebraic normal form of a truth table on F_2^d (Moebius transform).
  ladder(E, qfun, c) the ladder of S0822, written from scratch: Dickson reduction of q + c + 1
                     into products of affine forms, then the telescoping sum; returns states.
"""
import itertools


def flat_basis(S):
    S = sorted(S)
    if not S or len(S) & (len(S) - 1):
        return None
    x0, lead = S[0], {}
    for x in S:
        d = x ^ x0
        while d:
            hb = d.bit_length() - 1
            if hb in lead:
                d ^= lead[hb]
            else:
                lead[hb] = d
                break
    B = list(lead.values())
    if (1 << len(B)) != len(S):
        return None
    pts = {param(x0, B, y) for y in range(1 << len(B))}
    return (x0, B) if pts == set(S) else None


def param(x0, B, y):
    for j, b in enumerate(B):
        if (y >> j) & 1:
            x0 ^= b
    return x0


def anf(tt, d):
    a = list(tt)
    for j in range(d):
        for y in range(1 << d):
            if (y >> j) & 1:
                a[y] ^= a[y ^ (1 << j)]
    return {y for y in range(1 << d) if a[y]}      # monomials as bitmasks


def clifford_parts(s, A):
    """s state, A its support (a flat). Returns (z0, lam, q) with lam, q dicts point -> 0/1 and
    i^{s[x]} = i^{z0} i^{lam(x)} (-1)^{q(x)}; asserts the decomposition is exact."""
    x0, B = flat_basis(A)
    d, z0 = len(B), int(s[x0])
    a = [(int(s[param(x0, B, 1 << j)]) - z0) % 4 for j in range(d)]
    alpha = [aj & 1 for aj in a]
    lam, q = {}, {}
    for y in range(1 << d):
        x = param(x0, B, y)
        l = sum(alpha[j] for j in range(d) if (y >> j) & 1) & 1
        rest = (int(s[x]) - z0 - l) % 4
        assert rest % 2 == 0, "not a Clifford phase"
        lam[x], q[x] = l, rest // 2
    tq = [q[param(x0, B, y)] for y in range(1 << d)]
    tl = [lam[param(x0, B, y)] for y in range(1 << d)]
    assert all(bin(m).count("1") <= 2 for m in anf(tq, d)), "q not quadratic"
    assert all(bin(m).count("1") <= 1 for m in anf(tl, d)), "lam not affine"
    return z0, lam, q


def pmul(f, g):
    out = set()
    for a in f:
        for b in g:
            out ^= {a | b}
    return out


def ev(f, y):
    return sum(1 for m in f if (y & m) == m) & 1


def dickson(poly):
    """poly: set of monomials (degree <= 2).  Returns ([(l1, l2), ...], aff) with
    poly = sum l1 l2 + aff over F_2, at most (#variables)/2 products."""
    poly, prods = set(poly), []
    while True:
        quad = [m for m in poly if bin(m).count("1") == 2]
        if not quad:
            return prods, poly
        ab = quad[0]
        a = ab & -ab
        b = ab ^ a
        Ap = {m ^ a for m in poly if m & a and m != ab}
        Bp = {m ^ b for m in poly if m & b and m != ab}
        R = {m for m in poly if not (m & ab)}
        prods.append(({a} ^ Bp, {b} ^ Ap))
        poly = pmul(Ap, Bp) ^ R


def ladder(n, E, qfun, c):
    """states (exponent arrays) summing with coefficients 1 to the indicator of
    {x in E: q(x) = c}; at most floor(dim E/2) + 1 of them (zeros dropped)."""
    x0, B = flat_basis(E)
    d = len(B)
    pts = [param(x0, B, y) for y in range(1 << d)]
    poly = anf([qfun[x] ^ c ^ 1 for x in pts], d)       # q + c + 1
    prods, aff = dickson(poly)
    assert len(prods) <= d // 2
    ps = [pmul(l1, l2) for l1, l2 in prods] + [aff]
    out = []
    for j in range(len(ps)):
        tail = set()
        for p in ps[j + 1:]:
            tail ^= p
        s = [-1] * (1 << n)
        for y, x in enumerate(pts):
            if ev(ps[j], y):
                s[x] = 2 * ev(tail, y)
        if any(v >= 0 for v in s):
            out.append(s)
    for y, x in enumerate(pts):                         # telescoping check
        tot = sum((1 if s[x] == 0 else -1) for s in out if s[x] >= 0)
        assert tot == (1 if qfun[x] == c else 0)
    return out
