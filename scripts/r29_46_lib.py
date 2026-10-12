#!/usr/bin/env python3
"""Round 29 route 46 (referee of route 36): own stabilizer enumeration, independent of
r26_04_amax / r29_36_*.  A stabilizer ray on N qubits is tau * 1_A, A = o + rowspace(G) an affine
flat of dimension d (G in reduced row echelon form, o zero on the pivot columns) and
tau(z) = i^(l.z) (-1)^(sum_{j<k} q_jk z_j z_k), z in F_2^d, l in Z_4^d (so tau(0) = 1: one
representative per ray).  Index of x = sum_j x_j 2^(N-1-j) (x_0 most significant).
"""
import itertools
import numpy as np

MU4 = [1, 1j, -1, -1j]


def rref_subspaces(N, d):
    """all d-dim subspaces of F_2^N as (pivots, list of d basis rows as int bitmasks)."""
    out = []
    for piv in itertools.combinations(range(N), d):
        free = [(r, c) for r in range(d) for c in range(N) if c > piv[r] and c not in piv]
        for bits in itertools.product([0, 1], repeat=len(free)):
            rows = [1 << (N - 1 - piv[r]) for r in range(d)]
            for (r, c), b in zip(free, bits):
                if b:
                    rows[r] |= 1 << (N - 1 - c)
            out.append((piv, rows))
    return out


def flats(N, d):
    """all affine flats of dim d: list of index arrays x(z), z in F_2^d (z_0 most significant)."""
    res = []
    for piv, rows in rref_subspaces(N, d):
        pivmask = sum(1 << (N - 1 - p) for p in piv)
        for o in range(1 << N):
            if o & pivmask:
                continue
            pts = []
            for z in itertools.product([0, 1], repeat=d):
                x = o
                for zj, r in zip(z, rows):
                    if zj:
                        x ^= r
                pts.append(x)
            res.append(np.array(pts))
    return res


def phase_tables(d):
    """(L, Q): L[l_idx, z] = l.z mod 4 over l in Z_4^d, Q[q_idx, z] = q(z) mod 2."""
    if d == 0:
        return np.zeros((1, 1), dtype=np.int64), np.zeros((1, 1), dtype=np.int64)
    Z =np.array(list(itertools.product([0, 1], repeat=d)), dtype=np.int64).reshape(-1, d)
    Ls = np.array(list(itertools.product(range(4), repeat=d)), dtype=np.int64).reshape(-1, d)
    pairs = [(j, k) for j in range(d) for k in range(j + 1, d)]
    L = (Ls @ Z.T) % 4
    if not pairs:
        return L, np.zeros((1, len(Z)), dtype=np.int64)
    Qs = np.array(list(itertools.product([0, 1], repeat=len(pairs))), dtype=np.int64).reshape(-1, len(pairs))
    if pairs:
        ZZ = np.array([[z[j] * z[k] for (j, k) in pairs] for z in Z], dtype=np.int64)
        Q = (Qs @ ZZ.T) % 2
    else:
        Q = np.zeros((1, len(Z)), dtype=np.int64)
    return L, Q


def state_chunks(N, dims):
    """yield arrays (rows = stabilizer rays, entries in mu_4 u {0}) over the given support dims;
    one chunk per flat."""
    I = np.array(MU4)
    for d in dims:
        L, Q = phase_tables(d)
        lb = max(1, 65536 // Q.shape[0])                         # l-block size
        for pts in flats(N, d):
            for l0 in range(0, L.shape[0], lb):
                E = (L[l0:l0 + lb, None, :] + 2 * Q[None, :, :]) % 4
                E = E.reshape(-1, 1 << d)
                S = np.zeros((E.shape[0], 1 << N), dtype=complex)
                S[:, pts] = I[E]
                yield S


def all_states(N, dims=None):
    dims = range(N + 1) if dims is None else dims
    return np.concatenate(list(state_chunks(N, dims)), axis=0)


def vpi(re, im):
    """2-adic valuation v_{1+i} of the Gaussian integer re + i im (None for 0)."""
    re, im = int(re), int(im)
    if re == 0 and im == 0:
        return None
    v = 0
    while (re + im) % 2 == 0:
        re, im = (re + im) // 2, (im - re) // 2
        v += 1
    return v
