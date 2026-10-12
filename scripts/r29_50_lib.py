#!/usr/bin/env python3
"""Round 29 route 50 (referee of route 47): own cell/coordinate code for two-strand chains.
Chains are built with route 03's builder (same rng stream as r29_47_vals.py); everything else
(atoms, relation, coordinates, valuations) is computed here independently, exactly."""
import sys, os, random
from fractions import Fraction as Fr
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import r29_03_halving as h03

GV = {0: (1, 0), 1: (0, 1), 2: (-1, 0), 3: (0, -1)}


def chains(m, L, seed, trials):
    rng, out = random.Random(seed), []
    while len(out) < trials:
        ch = h03.build(m, L, rng, False)
        if ch is not None:
            out.append(ch)
    return out


def cells(ch):
    """atoms [F0_1, F0_2, N0, (H^k_a, N^k_a) for a, k] as point sets; pieces in route-03 order."""
    st, m = ch["states"], ch["m"]
    L = (len(st) - 2) // 4
    sup = lambda s: {int(p) for p in np.nonzero(s >= 0)[0]}
    lev = lambda S, k: {p for p in S if p >> m == k}
    B = lambda k, a: st[2 + 4 * k + a]          # B^k_a, k = 0..L-1
    U = lambda k, a: st[4 * k + a]              # u'^k_a, k = 1..L
    F0 = [lev(sup(B(0, a)), 0) for a in (0, 1)]
    N0 = lev(sup(st[1]), 0) - F0[0] - F0[1]
    atoms = [F0[0], F0[1], N0]
    for a in (0, 1):
        for k in range(1, L + 1):
            T = lev(sup(B(k - 1, a)), k)
            if k < L:
                H = T & lev(sup(B(k, a)), k)
            else:
                H = {p for p in T if U(k, a)[p] == B(k - 1, a)[p]}
            atoms += [H, T - H]
    # independent check: the atoms are exactly the signature classes of the pieces
    allp = set().union(*atoms)
    assert sum(len(A) for A in atoms) == len(allp)
    assert allp == set().union(*[sup(s) for s in st])
    for A in atoms:
        assert A and len({tuple(int(s[p]) for s in st) for p in A}) == 1
    assert len({tuple(int(s[min(A)]) for s in st) for A in atoms}) == len(atoms)
    return atoms, L


def piece_matrix(ch, atoms):
    """K x M real integer matrix of piece values on atoms (pieces are +-1 valued)."""
    st = ch["states"]
    P = [[0 if s[min(A)] < 0 else GV[int(s[min(A)])][0] for s in st] for A in atoms]
    for A in atoms:
        for s in st:
            assert s[min(A)] < 0 or GV[int(s[min(A)])][1] == 0
    return P


def relation(P):
    """exact: the integer w with w P = 0 (V has codimension one in the atom space)."""
    K, M = len(P), len(P[0])
    A = [[Fr(P[a][l]) for l in range(M)] + [Fr(int(a == j)) for j in range(K)] for a in range(K)]
    r, piv_rows = 0, []
    for col in range(M):
        pr = next(i for i in range(r, K) if A[i][col] != 0)
        A[r], A[pr] = A[pr], A[r]
        A[r] = [x / A[r][col] for x in A[r]]
        for i in range(K):
            if i != r and A[i][col] != 0:
                A[i] = [x - A[i][col] * y for x, y in zip(A[i], A[r])]
        r += 1
    assert all(x == 0 for x in A[M][:M])          # row M is the left null vector
    w = A[M][M:]
    den = 1
    for x in w:
        den = den * x.denominator // np.gcd(den, x.denominator)
    return [int(x * den) for x in w]


def coords(P, w):
    """rows (drop one atom with w != 0), integer Ninv (M x M) and den: den * x = Ninv c[rows]."""
    K, M = len(P), len(P[0])
    drop = next(a for a in range(K) if w[a] != 0)
    rows = [a for a in range(K) if a != drop]
    A = [[Fr(P[a][l]) for l in range(M)] + [Fr(int(i == j)) for j in range(M)] for i, a in enumerate(rows)]
    for col in range(M):
        pr = next(i for i in range(col, M) if A[i][col] != 0)
        A[col], A[pr] = A[pr], A[col]
        A[col] = [x / A[col][col] for x in A[col]]
        for i in range(M):
            if i != col and A[i][col] != 0:
                A[i] = [x - A[i][col] * y for x, y in zip(A[i], A[col])]
    inv = [row[M:] for row in A]
    den = 1
    for row in inv:
        for x in row:
            den = den * x.denominator // np.gcd(den, x.denominator)
    Ninv = np.array([[int(x * den) for x in row] for row in inv], dtype=np.int64)
    # check: Ninv P[rows] = den I
    assert (Ninv @ np.array([P[a] for a in rows], dtype=np.int64) == den * np.eye(M, dtype=np.int64)).all()
    return rows, Ninv, int(den)


def v2v(x):
    """vectorised 2-adic valuation of int64 array (zero -> 10**6)."""
    x = np.asarray(x, dtype=np.int64)
    low = x & -x
    out = np.where(x == 0, 10 ** 6, 0)
    nz = x != 0
    out[nz] = np.round(np.log2(low[nz].astype(np.float64))).astype(np.int64)
    return out


def gvv(re, im):
    """vectorised varpi-adic valuation of Gaussian integers re + i im."""
    m = np.minimum(v2v(re), v2v(im))
    big = m >= 10 ** 6
    mm = np.where(big, 0, m)
    odd = (((re >> mm) & 1) == 1) & (((im >> mm) & 1) == 1)
    return np.where(big, 10 ** 6, 2 * mm + odd.astype(np.int64))
