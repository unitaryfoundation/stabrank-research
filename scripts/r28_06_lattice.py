#!/usr/bin/env python3
"""Referee lattice routines (round 28 route 06): exact R-lattice data of a stabilizer span
through Z-lattices in Z^{2*DIM} (real embedding), R = Z[i]_(1+i).

For a span V with ray generators g_1..g_k (complex vectors with entries in {0,+-1,+-i}):
  L_S^Z = Z-span of {g_j, i g_j};  L_V^Z = saturation = V cap Z[i]^DIM.
  Smith form of the generator matrix gives Z_2-invariants of L_V/L_S (length = sum v_2(d_i)).
  a_max(V) = min a with varpi^a L_V subset L_S tensor Z_(2)  (tested on a saturation basis).
  e_min(V,t) = min e with varpi^e t in L_S tensor Z_(2)      (Nakayama, S0101).
"""
from fractions import Fraction
import numpy as np


def embed(v):
    return [int(round(z.real)) for z in v] + [int(round(z.imag)) for z in v]


def mul_varpi(row):
    n = len(row) // 2
    x, y = row[:n], row[n:]
    return [a - b for a, b in zip(x, y)] + [a + b for a, b in zip(x, y)]


def snf_right(A):
    """Smith diagonalisation by unimodular ops; returns (diag list, M) with
    rowspace(A) = sum_i d_i Z M_i, M unimodular (rows M_i), saturation = sum_i Z M_i (i < r)."""
    A = [list(r) for r in A]
    m, n = len(A), len(A[0])
    M = [[int(i == j) for j in range(n)] for i in range(n)]
    diag = []
    k = 0
    while k < min(m, n):
        # pivot: smallest nonzero |entry| in A[k:, k:]
        best = None
        for i in range(k, m):
            for j in range(k, n):
                if A[i][j] != 0 and (best is None or abs(A[i][j]) < abs(A[best[0]][best[1]])):
                    best = (i, j)
        if best is None:
            break
        i, j = best
        A[k], A[i] = A[i], A[k]
        if j != k:
            for r in range(m):
                A[r][k], A[r][j] = A[r][j], A[r][k]
            M[k], M[j] = M[j], M[k]
        while True:
            p = A[k][k]
            done = True
            for i in range(k + 1, m):  # clear column k by row ops
                q = A[i][k] // p
                if q:
                    A[i] = [x - q * y for x, y in zip(A[i], A[k])]
                if A[i][k] != 0:
                    done = False
            for j in range(k + 1, n):  # clear row k by column ops: col_j -= q col_k
                q = A[k][j] // p
                if q:
                    for r in range(m):
                        A[r][j] -= q * A[r][k]
                    # inverse op on M: row_k += q row_j  (E = I - q E_{kj}, E^{-1} = I + q E_{kj})
                    M[k] = [x + q * y for x, y in zip(M[k], M[j])]
                if A[k][j] != 0:
                    done = False
            if done:
                break
            # move the new smallest nonzero entry of row k / column k to the pivot
            best = (k, k)
            for i in range(k, m):
                if A[i][k] != 0 and abs(A[i][k]) < abs(A[best[0]][best[1]]):
                    best = (i, k)
            for j in range(k, n):
                if A[k][j] != 0 and abs(A[k][j]) < abs(A[best[0]][best[1]]):
                    best = (k, j)
            i, j = best
            A[k], A[i] = A[i], A[k]
            if j != k:
                for r in range(m):
                    A[r][k], A[r][j] = A[r][j], A[r][k]
                M[k], M[j] = M[j], M[k]
        d = A[k][k]
        if d < 0:
            for r in range(m):
                A[r][k] = -A[r][k]
            M[k] = [-x for x in M[k]]
            d = -d
        diag.append(d)
        k += 1
    return diag, M


def solve_coords(basis, v):
    """Coordinates of v in the Q-span of basis rows (exact), or None."""
    rows = [[Fraction(x) for x in b] + [Fraction(int(i == j)) for j in range(len(basis))]
            for i, b in enumerate(basis)]
    n = len(basis[0])
    # row reduce [B | I]
    piv = []
    r = 0
    for c in range(n):
        p = None
        for i in range(r, len(rows)):
            if rows[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        pv = rows[r][c]
        rows[r] = [x / pv for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    assert r == len(basis), "basis rows dependent"
    coords = [Fraction(0)] * len(basis)
    resid = [Fraction(x) for x in v]
    for i, c in enumerate(piv):
        f = resid[c]
        if f != 0:
            coords = [x + f * y for x, y in zip(coords, rows[i][n:])]
            resid = [x - f * y for x, y in zip(resid, rows[i][:n])]
    if any(x != 0 for x in resid):
        return None
    return coords


def v2(n):
    n = abs(n)
    if n == 0:
        return None
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def lattice_data(gens, targets=()):
    """gens: complex ray vectors spanning V. Returns dict with z2_invariants, length,
    a_max, and e_min for each target."""
    A = []
    for g in gens:
        A.append(embed(g))
        A.append(embed(1j * g))
    diag, M = snf_right(A)
    r = len(diag)
    sat = [M[i] for i in range(r)]
    LS = [[d * x for x in M[i]] for i, d in enumerate(diag)]

    def in_LS_2local(vec):
        c = solve_coords(LS, vec)
        if c is None:
            return False
        return all(x.denominator % 2 == 1 for x in c)

    def order(vec):
        e = 0
        w = list(vec)
        while not in_LS_2local(w):
            w = mul_varpi(w)
            e += 1
            assert e < 64
        return e

    a_max = max(order(s) for s in sat)
    inv = sorted((v2(d) for d in diag), reverse=True)
    return {
        "dimQi": r // 2,
        "z2_invariants": [b for b in inv if b > 0],
        "length": sum(inv),
        "a_max": a_max,
        "e_min": [order(embed(t)) for t in targets],
    }


if __name__ == "__main__":
    # tests on the two spans of a = u' x u' (hand values: a_max = 2, e_min = 2, R/varpi^2)
    DIM = 16
    x = np.arange(DIM)
    b = [(x >> j) & 1 for j in range(4)]
    one = np.ones(DIM, dtype=np.complex128)
    g2 = (-1.0) ** (b[0] * b[1] + b[2] * b[3]) + 0j
    d15 = np.zeros(DIM, dtype=np.complex128)
    d15[15] = 1
    h1 = (-1.0) ** (b[0] * b[1]) + 0j
    h2 = (-1.0) ** (b[2] * b[3]) + 0j
    a = ((1 - b[0] * b[1]) * (1 - b[2] * b[3])).astype(np.complex128)
    print("span1", lattice_data([one, g2, d15], [a]))
    print("span2", lattice_data([h1, h2, d15], [a]))
    # 1_{|x|<=2} = 1/2 (1 - (-1)^{e1+e2}) + delta_0
    w = b[0] + b[1] + b[2] + b[3]
    e12 = (w * (w + 1) // 2) % 2
    t = (w <= 2).astype(np.complex128)
    d0 = np.zeros(DIM, dtype=np.complex128)
    d0[0] = 1
    print("|x|<=2", lattice_data([one, (-1.0) ** e12 + 0j, d0], [t]))
    # controls: a Pauli pair span(1, (-1)^{x0}) has L_V/L_S = R/varpi^2 (a_max 2);
    # a span of two disjoint flats is depth 0.
    print("pair", lattice_data([one, (-1.0) ** b[0] + 0j], [one]))
    print("disjoint", lattice_data([(b[0] == 0).astype(np.complex128), (b[0] == 1).astype(np.complex128)], [one]))
    # mod-4 sieve on 4 qubits: t2 = 1/2 (1_odd + (-1)^{e2} 1_odd), depth 2 in that span
    odd = (w % 2 == 1).astype(np.complex128)
    e2 = (w * (w - 1) // 2) % 2
    t2 = (w == 1).astype(np.complex128)
    print("sieve", lattice_data([odd, (-1.0) ** e2 * odd], [t2]))
