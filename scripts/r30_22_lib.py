#!/usr/bin/env python3
"""Round 30 route 22: 2-adic Smith invariants and real stabilizer restrictions to a point set.
Points of F_2^r are ints (bitmasks).  All lattices are real (Z_(2)); the varpi-exponent over
R = Z[i]_(1+i) of a real lattice quotient is twice the 2-adic exponent."""
import numpy as np

KB = 40
MASK = np.uint64((1 << KB) - 1)


def v2arr(A):
    """2-adic valuations of a uint64 array (entries mod 2^KB); 99 for zero."""
    A = A & MASK
    low = A & ((~A) + np.uint64(1))
    out = np.full(A.shape, 99, dtype=np.int64)
    nz = A != 0
    out[nz] = np.log2(low[nz].astype(np.float64)).round().astype(np.int64)
    return out


def inv_odd(u):
    return pow(int(u), -1, 1 << KB)


def smith2(M):
    """2-adic valuations of the nonzero invariant factors of an integer matrix (list or array)."""
    A = (np.array(M, dtype=np.int64) % (1 << KB)).astype(np.uint64)
    vals = []
    while A.size and A.shape[0] and A.shape[1]:
        V = v2arr(A)
        m = int(V.min())
        if m >= KB:
            break
        i, j = np.unravel_index(np.argmin(V), V.shape)
        vals.append(int(m))
        p = int(A[i, j])
        u = inv_odd(p >> m)
        col = A[:, j].copy()
        # f_k = col_k / p = (col_k >> m) * u  (valid: v(col_k) >= m)
        f = np.array([((int(c) >> m) * u) & ((1 << KB) - 1) for c in col], dtype=np.uint64)
        A = (A - (f[:, None] * A[i][None, :])) & MASK  # kill column j (row ops)
        A = np.delete(np.delete(A, i, axis=0), j, axis=1)  # row i now only pivot (col ops)
    return vals


def span_basis(vecs):
    """F_2 basis (list of ints) of the span of integer bitmasks, with reduce function."""
    basis = []
    for v in vecs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
            basis.sort(reverse=True)
    return basis


def in_span(basis, v):
    for b in basis:
        v = min(v, v ^ b)
    return v == 0


def coords(basis, v):
    """coordinates of v in the (reduced, sorted) basis; basis must be in echelon by min-trick."""
    c = []
    for b in basis:
        if v ^ b < v:
            v ^= b
            c.append(1)
        else:
            c.append(0)
    assert v == 0
    return c


def quad_eval_space(Q):
    """F_2 column space (list of row-vectors over Q as bitmasks over Q-index) of degree<=2
    polynomials in affine coordinates of aff(Q), evaluated on the points of Q."""
    q0 = Q[0]
    basis = span_basis([x ^ q0 for x in Q[1:]])
    C = [coords(basis, x ^ q0) for x in Q]
    d = len(basis)
    mons = [[1] * len(Q)] + [[c[i] for c in C] for i in range(d)]
    mons += [[c[i] & c[j] for c in C] for i in range(d) for j in range(i + 1, d)]
    funcs = [sum(b << k for k, b in enumerate(m)) for m in mons]
    return span_basis(funcs), basis, q0
