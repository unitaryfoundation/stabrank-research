#!/usr/bin/env python3
"""Round 30 route 15: exact R-lattice tools, R = Z[i] localised at varpi = 1+i, computed modulo
2^KB (= varpi^(2 KB)) with Python integers.  A Gaussian integer is a pair (a, b) = a + b i.
  smith_LV(B)        -> R-basis of L_V = V cap R^N for V = column span of B (exact Smith form)
  echelon(G)         -> column echelon form of the R-module L_G spanned by the columns of G
  exponent(ech, t)   -> least e with varpi^e t in L_G (t must lie in the K-span of G)
Matrices are lists of rows of pairs.  Precision losses (divisions by varpi) are far below KB."""
KB = 1400
MOD = 1 << KB
INF = 10 ** 9
ZERO_V = KB  # valuations >= this are treated as 0 (true valuations here are < 300)


def val(z):
    a, b = z[0] % MOD, z[1] % MOD
    if a == 0 and b == 0:
        return INF
    s = min(((x & -x).bit_length() - 1) if x else KB for x in (a, b))
    a, b = a >> s, b >> s
    v = 2 * s + (1 if (a & 1) == (b & 1) else 0)
    return INF if v >= ZERO_V else v


def mul(x, y):
    return ((x[0] * y[0] - x[1] * y[1]) % MOD, (x[0] * y[1] + x[1] * y[0]) % MOD)


def sub(x, y):
    return ((x[0] - y[0]) % MOD, (x[1] - y[1]) % MOD)


def div_pi(z, d):
    """z / varpi^d (requires v(z) >= d); z (1-i)/2 = ((a+b)/2, (b-a)/2)."""
    a, b = z[0] % MOD, z[1] % MOD
    for _ in range(d):
        a, b = ((a + b) % MOD) >> 1, ((b - a) % MOD) >> 1
    return (a, b)


def inv_unit(u):
    a, b = u[0] % MOD, u[1] % MOD
    nrm = (a * a + b * b) % MOD
    ni = pow(nrm, -1, MOD)
    return ((a * ni) % MOD, (-b * ni) % MOD)


def quot(x, p, d, pinv):
    """x / p for p = varpi^d * unit, pinv = unit^{-1}."""
    return mul(div_pi(x, d), pinv)


def pi_pow(e):
    z = (1, 0)
    for _ in range(e):
        z = mul(z, (1, 1))
    return z


def smith_LV(B):
    """B: N x M (full column rank).  Returns the first M columns of P (B = P D Q), an R-basis of L_V."""
    A = [list(r) for r in B]
    N, M = len(A), len(A[0])
    P = [[(1, 0) if i == j else (0, 0) for j in range(N)] for i in range(N)]
    for s in range(M):
        best = (INF, -1, -1)
        for i in range(s, N):
            for j in range(s, M):
                v = val(A[i][j])
                if v < best[0]:
                    best = (v, i, j)
        d, i0, j0 = best
        assert d < INF, "rank deficient"
        A[s], A[i0] = A[i0], A[s]
        for r in P:
            r[s], r[i0] = r[i0], r[s]
        for r in A:
            r[s], r[j0] = r[j0], r[s]
        pinv = inv_unit(div_pi(A[s][s], d))
        for i in range(s + 1, N):
            if val(A[i][s]) < INF:
                f = quot(A[i][s], A[s][s], d, pinv)
                A[i] = [sub(A[i][c], mul(f, A[s][c])) for c in range(M)]
                for r in P:  # column s of P += f * column i
                    r[s] = ((r[s][0] + mul(f, r[i])[0]) % MOD, (r[s][1] + mul(f, r[i])[1]) % MOD)
        for c in range(s + 1, M):
            if val(A[s][c]) < INF:
                f = quot(A[s][c], A[s][s], d, pinv)
                for r in A:
                    r[c] = sub(r[c], mul(f, r[s]))
    return [[P[i][s] for i in range(N)] for s in range(M)]  # list of column vectors


def echelon(cols):
    """cols: list of column vectors (length N).  Column echelon form over R by column operations:
    returns pivots [(row, column vector, d, unit inverse)] whose R-span is L_G."""
    C = [list(c) for c in cols]
    N = len(C[0]) if C else 0
    piv = []
    for i in range(N):
        best, jb = INF, -1
        for j, c in enumerate(C):
            v = val(c[i])
            if v < best:
                best, jb = v, j
        if jb < 0:
            continue
        p = C.pop(jb)
        pinv = inv_unit(div_pi(p[i], best))
        for c in C:
            if val(c[i]) < INF:
                f = quot(c[i], p[i], best, pinv)
                for r in range(i, N):
                    c[r] = sub(c[r], mul(f, p[r]))
        piv.append((i, p, best, pinv))
        C = [c for c in C if any(val(x) < INF for x in c[i + 1:])]
    return piv


def exponent(piv, t, E=160):
    """least e >= 0 with varpi^e t in the R-span of the echelon; None if t is not in the K-span
    or the exponent exceeds E."""
    r = [mul(pi_pow(E), x) for x in t]
    mv = INF
    for i, p, d, pinv in piv:
        v = val(r[i])
        if v == INF:
            continue
        if v < d:
            return None
        f = quot(r[i], p[i], d, pinv)
        mv = min(mv, val(f))
        r = [sub(r[k], mul(f, p[k])) if k >= i else r[k] for k in range(len(r))]
    if any(val(x) < INF for x in r):
        return None
    return 0 if mv == INF else max(0, E - mv)


def lattice_exponent(B, Bprime):
    """exponent of (L_V + L_{B'}) / L_{B'} for V = span B (B a basis, B subset of span B')."""
    LV = smith_LV([list(row) for row in zip(*B)])
    piv = echelon(Bprime)
    es = [exponent(piv, t) for t in LV]
    return None if any(e is None for e in es) else max(es)
