#!/usr/bin/env python3
"""Round 29 route 25 (referee wave): own helpers, written independently of r29_17_* and r26_01_*.
all_states(n): every stabilizer ray once, as int8 codes (-1 off support, k = value i^k), value 1 at
the least support point; flats built as subspaces (BFS) times coset representatives.
gval / gdet / dd_exps: exact varpi-adic valuation, Gaussian Bareiss determinant, determinantal-divisor
exponents (small matrices only).  rank2_groups: projective collision test for rank <= 2 (floating,
every hit re-checked by an SVD rank test)."""
import itertools
import numpy as np


def subspaces(n):
    out, frontier = {frozenset([0])}, {frozenset([0])}
    while frontier:
        new = set()
        for W in frontier:
            for v in range(1, 1 << n):
                if v not in W:
                    new.add(W | frozenset(w ^ v for w in W))
        new -= out
        out |= new
        frontier = new
    return out


def all_states(n):
    rows = []
    for W in sorted(subspaces(n), key=len):
        basis, cur = [], {0}
        for w in sorted(W):
            if w not in cur:
                basis.append(w)
                cur |= {c ^ w for c in cur}
        k = len(basis)
        reps = sorted({min(b ^ w for w in W) for b in range(1 << n)})
        pairs = list(itertools.combinations(range(k), 2))
        ys = list(range(1 << k))
        lin = np.array([[y >> j & 1 for j in range(k)] for y in ys], dtype=np.int64)
        quad = np.array([[(y >> j & 1) * (y >> l & 1) for (j, l) in pairs] for y in ys], dtype=np.int64)
        if not pairs:
            quad = np.zeros((len(ys), 0), dtype=np.int64)
        offs = [np.bitwise_xor.reduce([basis[j] for j in range(k) if y >> j & 1] + [0]) for y in ys]
        for a in itertools.product(range(4), repeat=k):
            za = lin @ np.array(a, dtype=np.int64) if k else np.zeros(1, dtype=np.int64)
            for B in itertools.product(range(2), repeat=len(pairs)):
                z = (za + 2 * (quad @ np.array(B, dtype=np.int64) if pairs else 0)) % 4
                for b in reps:
                    s = np.full(1 << n, -1, dtype=np.int8)
                    for y, o in enumerate(offs):
                        s[b ^ o] = z[y]
                    rows.append(s)
    return np.array(rows, dtype=np.int8)


PH = np.array([1, 1j, -1, -1j, 0], dtype=complex)


def to_complex(codes):
    c = np.asarray(codes).astype(np.int64)
    return PH[np.where(c < 0, 4, c)]


def gval(z):
    a, b = z
    if a == 0 and b == 0:
        return 10 ** 9
    v = 0
    while a % 2 == 0 and b % 2 == 0:
        a, b, v = a // 2, b // 2, v + 2
    return v + (1 if (a - b) % 2 == 0 else 0)


def gmul(x, y):
    return (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])


def gdivx(x, y):
    """exact division x / y in Z[i]."""
    nn = y[0] ** 2 + y[1] ** 2
    p = gmul(x, (y[0], -y[1]))
    assert p[0] % nn == 0 and p[1] % nn == 0
    return (p[0] // nn, p[1] // nn)


def gdet(M):
    """exact determinant of a square matrix of Gaussian integers (pairs), fraction-free Bareiss."""
    M, n, sign, prev = [list(r) for r in M], len(M), 1, (1, 0)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != (0, 0)), None)
        if p is None:
            return (0, 0)
        if p != c:
            M[c], M[p], sign = M[p], M[c], -sign
        for r in range(c + 1, n):
            for j in range(c + 1, n):
                num = gmul(M[r][j], M[c][c])
                sub = gmul(M[r][c], M[c][j])
                M[r][j] = gdivx((num[0] - sub[0], num[1] - sub[1]), prev)
        prev = M[c][c]
    d = M[n - 1][n - 1]
    return (sign * d[0], sign * d[1])


def dd_exps(N):
    """varpi-exponents of the invariant factors of the K x C Gaussian-integer matrix N (list of rows),
    from determinantal divisors D_k = min valuation of k x k minors; stops at the rank."""
    K, C, D, out = len(N), len(N[0]), [0], []
    for k in range(1, min(K, C) + 1):
        m = min(gval(gdet([[N[r][c] for c in cc] for r in rr]))
                for rr in itertools.combinations(range(K), k) for cc in itertools.combinations(range(C), k))
        if m >= 10 ** 9:
            break
        out.append(m - D[-1])
        D.append(m)
    return out


def rank2_groups(t, S, seed=1, tol=1e-8):
    """S: complex rows (distinct stabilizer rays), t: target.  Groups of rows whose projections mod t are
    proportional and nonzero; a group of size >= 2 is the ray set of a 2-dim span containing t (if t is
    not itself a stabilizer state).  Returns list of index groups (size >= 2) and the rows killed."""
    rng = np.random.default_rng(seed)
    tn = t / np.linalg.norm(t)
    R = S - np.outer(S @ tn.conj(), tn)
    nr = np.linalg.norm(R, axis=1)
    killed = np.nonzero(nr < tol)[0]
    h1, h2 = rng.normal(size=(2, len(t))) + 1j * rng.normal(size=(2, len(t)))
    ok = nr >= tol
    f = np.full(len(S), np.nan + 0j)
    f[ok] = (R[ok] @ h2) / (R[ok] @ h1)
    idx = np.nonzero(ok)[0]
    order = idx[np.lexsort((f[idx].imag, f[idx].real))]
    groups, cur = [], [order[0]] if len(order) else []
    for a, b in zip(order[:-1], order[1:]):
        if abs(f[a] - f[b]) < 1e-7 * (1 + abs(f[a])):
            cur.append(b)
        else:
            if len(cur) > 1:
                groups.append(cur)
            cur = [b]
    if len(cur) > 1:
        groups.append(cur)
    for g in groups:  # re-check: t, S[g] span a 2-dim space
        sv = np.linalg.svd(np.vstack([t] + [S[i] for i in g]), compute_uv=False)
        assert sv[2] < 1e-9 * sv[0], "false collision"
    return groups, killed
