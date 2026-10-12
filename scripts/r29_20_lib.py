#!/usr/bin/env python3
"""Round 29 route 20 (referee of route 16): exact helpers, independent of route 16's code.
Real vectors only (all chains checked here have values in {0, +1, -1}).  Exact Fractions.
Valuations: v_varpi(q) = 2 v_2(q) for q in Q (varpi = 1+i, R = Z[i]_(varpi), R cap Q = Z_(2));
a Z_(2)-basis of a lattice spanned by real vectors is an R-basis of its R-span (R free over Z_(2)).
"""
from fractions import Fraction as Fr


def span_dirs(S):
    p0 = min(S)
    lead = {}
    for x in S:
        d = x ^ p0
        while d:
            hb = d.bit_length() - 1
            if hb in lead:
                d ^= lead[hb]
            else:
                lead[hb] = d
                break
    return p0, sorted(lead.values())


def is_flat(S):
    S = set(S)
    if not S or len(S) & (len(S) - 1):
        return False
    return (1 << len(span_dirs(S)[1])) == len(S)


def is_real_stab(vec):
    """vec: dict point -> +-1 (support = keys).  Stabilizer iff support is a flat and, in affine
    coordinates y of the flat, (1 - f(y))/2 has algebraic degree <= 2 (Moebius transform)."""
    S = list(vec)
    if not is_flat(S) or any(v not in (1, -1) for v in vec.values()):
        return False
    p0, B = span_dirs(S)
    d = len(B)
    q = []
    for y in range(1 << d):
        x = p0
        for i in range(d):
            if (y >> i) & 1:
                x ^= B[i]
        q.append(0 if vec[x] == 1 else 1)
    for i in range(d):                       # ANF over F_2
        for y in range(1 << d):
            if (y >> i) & 1:
                q[y] ^= q[y ^ (1 << i)]
    return all(bin(y).count("1") <= 2 for y in range(1 << d) if q[y])


def v2(q):
    q = Fr(q)
    if q == 0:
        return 10 ** 9
    a, b, e = q.numerator, q.denominator, 0
    while a % 2 == 0:
        a //= 2; e += 1
    while b % 2 == 0:
        b //= 2; e -= 1
    return e


def echelon_Z2(rows):
    """R-basis (over Z_(2)) of the lattice spanned by rows: list of (pivot column, row)."""
    rows = [list(map(Fr, r)) for r in rows]
    basis = []
    K = len(rows[0]) if rows else 0
    for c in range(K):
        cand = [r for r in rows if r[c] != 0]
        if not cand:
            continue
        p = min(cand, key=lambda r: v2(r[c]))
        rows = [r for r in rows if r is not p]
        new = []
        for r in rows:
            if r[c] != 0:
                f = r[c] / p[c]                 # v2(f) >= 0: an element of Z_(2)
                r = [a - f * b for a, b in zip(r, p)]
            if any(r):
                new.append(r)
        rows = new
        basis.append((c, p))
    return basis


def coords(basis, t):
    """coefficients of t in an echelon basis, or None if t is not in the Q-span."""
    t = list(map(Fr, t))
    out = []
    for c, p in basis:
        d = t[c] / p[c]
        if d:
            t = [a - d * b for a, b in zip(t, p)]
        out.append(d)
    return out if not any(t) else None


def depth(basis, t):
    """e_min(V,t) = least e with varpi^e t in the lattice (S0101), as 2 * max(0, -min v_2)."""
    d = coords(basis, t)
    if d is None:
        return None
    return 2 * max(0, -min(v2(x) for x in d))


def rank(rows):
    rows = [list(map(Fr, r)) for r in rows]
    rk, K = 0, len(rows[0]) if rows else 0
    for c in range(K):
        pr = next((i for i in range(rk, len(rows)) if rows[i][c] != 0), None)
        if pr is None:
            continue
        rows[rk], rows[pr] = rows[pr], rows[rk]
        for i in range(len(rows)):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c] / rows[rk][c]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def atoms(states, N):
    """states: list of dict point -> value.  Atoms = classes of equal signature on the union."""
    sig = {}
    for p in range(N):
        s = tuple(st.get(p, 0) for st in states)
        if any(s):
            sig.setdefault(s, []).append(p)
    return list(sig.values())


def min_span_count(y, cands, cap):
    """least s such that s of the candidate vectors (exact) span a space containing y."""
    import itertools
    if not any(y):
        return 0, ()
    for s in range(1, cap + 1):
        for comb in itertools.combinations(range(len(cands)), s):
            A = [cands[i] for i in comb]
            r = rank(A)
            if r == s and rank(A + [y]) == s:
                return s, comb
    return None, ()
