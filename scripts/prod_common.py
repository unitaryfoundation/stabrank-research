"""Route R4 (round 6): chi(W_m tensor W_m).

Reduction used throughout: 1_{E_n} = U^{-1}(g_{n-1} tensor |1>) for a CNOT U
(writeup/wstate/main.tex, Lemma reduce), so
    chi(W_m tensor W_m') = chi(g_{m-1} tensor g_{m'-1}),
with g_k = 1_{{|x| <= 1}} on F_2^k.  This saves two qubits.

Exhaustive rank tests reuse scripts/dtop_common.py (streaming stabilizer
enumeration + canonical ray hash).
"""
import itertools
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dtop_common as dc


def g_vec(k):
    """g_k = 1_{{|x|<=1}} as a vector of length 2^k (index = integer of bit string)."""
    v = np.zeros(1 << k, dtype=np.complex128)
    v[0] = 1.0
    for i in range(k):
        v[1 << i] = 1.0
    return v


def target(k1, k2):
    """psi = g_{k1} tensor g_{k2} on n = k1+k2 qubits, normalised."""
    v = np.kron(g_vec(k1), g_vec(k2))
    return v / np.linalg.norm(v)


def load_all(n, dtype=np.complex128):
    """All stabilizer rays on n qubits as an (N, 2^n) array (may be big)."""
    Vs = []
    for V, _ in dc.iter_stab_chunks(n):
        Vs.append(V.astype(dtype))
    return np.concatenate(Vs)


def support_masks(V, tol=1e-9):
    """Integer bitmask of the support of each row (needs 2^n <= 63)."""
    nz = (np.abs(V) > tol).astype(np.uint64)
    D = V.shape[1]
    w = (np.uint64(1) << np.arange(D, dtype=np.uint64))
    return nz @ w


def exact_rank_le(psi, V, r, verbose=False):
    """Exhaustive test: is psi in the span of r stabilizer states from V?
    Returns a list of index tuples (possibly empty).  r in {1,2,3}."""
    psi = psi / np.linalg.norm(psi)
    if r == 1:
        c = V.conj() @ psi
        return [(int(j),) for j in np.nonzero(np.abs(np.abs(c) - 1.0) < 1e-8)[0]]
    if r == 2:
        Y = dc.orthonormal_rows(psi[None, :])
        W = dc.project_out(V, Y)
        h = dc.ray_hash(W)
        return _collide_pairs(h, psi, V)
    if r == 3:
        raise ValueError("use rank3_scan")
    raise ValueError(r)


def collide_groups(h):
    """Indices grouped by equal (nonzero) hash, only groups of size >= 2."""
    order = np.argsort(h, kind="stable")
    hs = h[order]
    groups = []
    i = 0
    N = len(hs)
    while i < N:
        j = i
        while j + 1 < N and hs[j + 1] == hs[i]:
            j += 1
        if j > i and hs[i] != 0:
            groups.append(order[i:j + 1])
        i = j + 1
    return groups


def _collide_pairs(h, psi, V):
    out = []
    for grp in collide_groups(h):
        for a, b in itertools.combinations(grp, 2):
            if verify(psi, V[[a, b]]):
                out.append((int(a), int(b)))
    return out


def verify(psi, S, tol=1e-8):
    """Is psi in the row span of S (rows = candidate stabilizer states)?"""
    c, *_ = np.linalg.lstsq(S.T, psi, rcond=None)
    return np.linalg.norm(S.T @ c - psi) < tol


def affine_subspaces(n):
    """All affine subspaces of F_2^n as integer bitmasks over the 2^n points."""
    out = []
    for d in range(n + 1):
        for M in dc.rref_subspaces(n, d):
            if d:
                Y = np.array(list(itertools.product([0, 1], repeat=d)), dtype=np.int64)
                pts = (Y @ M.astype(np.int64)) % 2
                idx = pts @ (1 << np.arange(n - 1, -1, -1))
            else:
                idx = np.zeros(1, dtype=np.int64)
            base = set(int(i) for i in idx)
            seen = set()
            for a in range(1 << n):
                cos = frozenset(i ^ a for i in base)
                if cos in seen:
                    continue
                seen.add(cos)
                mask = 0
                for i in cos:
                    mask |= 1 << i
                out.append((d, mask))
    return out
