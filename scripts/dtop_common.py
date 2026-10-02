"""Common machinery for route E1 (round 5, top Dicke layer).

Streaming enumeration of all stabilizer states on n qubits (one representative
per ray), Dicke/symmetric-subspace helpers, and a "projection-ray hash":
for a subspace Y (given by an orthonormal basis), two states s,t satisfy
span(s,t) meets Y nontrivially (s - lam*t in Y) iff their projections onto
Y^perp are proportional; we hash the canonical ray of that projection.
"""
import itertools
import math
import sys

import numpy as np

I4 = np.array([1, 1j, -1, -1j], dtype=np.complex128)
SCALE = float(2 ** 20)
_rng = np.random.default_rng(12345)
HASH_R1 = _rng.integers(1, 2 ** 61, size=4096, dtype=np.int64)
HASH_R2 = _rng.integers(1, 2 ** 61, size=4096, dtype=np.int64)


def rref_subspaces(n, d):
    out = []
    for pivots in itertools.combinations(range(n), d):
        free = [(r, c) for r in range(d) for c in range(n) if c > pivots[r] and c not in pivots]
        for bits in itertools.product([0, 1], repeat=len(free)):
            M = np.zeros((d, n), dtype=np.uint8)
            for r, p in enumerate(pivots):
                M[r, p] = 1
            for (r, c), b in zip(free, bits):
                M[r, c] = b
            out.append(M)
    return out


def num_stab(n):
    return 2 ** n * math.prod(2 ** j + 1 for j in range(1, n + 1))


def weights(n):
    return np.array([bin(x).count("1") for x in range(2 ** n)])


def dicke_basis(n):
    """Rows: normalised Dicke states D^n_k, k=0..n (orthonormal basis of Sym_n)."""
    w = weights(n)
    B = np.zeros((n + 1, 2 ** n), dtype=np.complex128)
    for k in range(n + 1):
        B[k, w == k] = 1.0 / math.sqrt(math.comb(n, k))
    return B


def iter_stab_chunks(n, chunk=1 << 17, dmin=0, dmax=None):
    """Yield (V, ids): V (num, 2^n) complex128 normalised stabilizer states, ids int64.
    id = base_d + ((Mi*2^(n-d) + ai)*2^C(d,2) + qi)*4^d + li  (mixed radix)."""
    if dmax is None:
        dmax = n
    D = 2 ** n
    base = 0
    for d in range(0, n + 1):
        Ms = rref_subspaces(n, d) if d > 0 else [np.zeros((0, n), dtype=np.uint8)]
        nq = 2 ** (d * (d - 1) // 2)
        nl = 4 ** d
        na = 2 ** (n - d)
        if d < dmin or d > dmax:
            base += len(Ms) * na * nq * nl
            continue
        Y = (np.array(list(itertools.product([0, 1], repeat=d)), dtype=np.int64)
             if d else np.zeros((1, 0), np.int64))
        pairs = [(i, j) for i in range(d) for j in range(i + 1, d)]
        ells = (np.array(list(itertools.product(range(4), repeat=d)), dtype=np.int64)
                if d else np.zeros((1, 0), np.int64))
        qs = (np.array(list(itertools.product([0, 1], repeat=len(pairs))), dtype=np.int64)
              if pairs else np.zeros((1, 0), np.int64))
        YY = (np.stack([Y[:, i] * Y[:, j] for (i, j) in pairs], axis=1)
              if pairs else np.zeros((Y.shape[0], 0), np.int64))
        lin = (ells @ Y.T) % 4                                   # (4^d, 2^d)
        quadall = (2 * (qs @ YY.T)) % 4                          # (nq, 2^d)
        qblock = max(1, chunk // nl)
        scale = 1.0 / math.sqrt(2 ** d)
        for Mi, M in enumerate(Ms):
            pivots = [int(np.argmax(M[r])) for r in range(d)]
            nonpiv = [c for c in range(n) if c not in pivots]
            X = (Y @ M.astype(np.int64)) % 2 if d else np.zeros((1, n), np.int64)
            for ai, a_bits in enumerate(itertools.product([0, 1], repeat=len(nonpiv))):
                a = np.zeros(n, dtype=np.int64)
                a[nonpiv] = a_bits
                idx = ((X + a) % 2) @ (1 << np.arange(n - 1, -1, -1))
                for q0 in range(0, nq, qblock):
                    q1 = min(nq, q0 + qblock)
                    expo = (lin[None, :, :] + quadall[q0:q1, None, :]) % 4  # (qb, 4^d, 2^d)
                    expo = expo.reshape(-1, Y.shape[0])
                    V = np.zeros((expo.shape[0], D), dtype=np.complex128)
                    V[:, idx] = I4[expo] * scale
                    first = base + ((Mi * na + ai) * nq + q0) * nl
                    ids = first + np.arange(expo.shape[0], dtype=np.int64)
                    yield V, ids
        base += len(Ms) * na * nq * nl


def all_stab(n):
    Vs, ids = [], []
    for V, i in iter_stab_chunks(n):
        Vs.append(V)
        ids.append(i)
    return np.concatenate(Vs), np.concatenate(ids)


def state_by_id(n, target_ids):
    """Regenerate states with the given ids (set) by re-walking the enumeration."""
    want = set(int(t) for t in target_ids)
    out = {}
    for V, ids in iter_stab_chunks(n):
        lo, hi = int(ids[0]), int(ids[-1])
        hits = [t for t in want if lo <= t <= hi]
        for t in hits:
            out[t] = V[t - lo].copy()
            want.discard(t)
        if not want:
            break
    return out


def ray_hash(W, tol=1e-9):
    """Canonical-ray hash of each row of W (complex). Zero rows hash to 0."""
    num, D = W.shape
    mag = np.abs(W)
    nz = mag > tol
    anynz = nz.any(axis=1)
    j = np.argmax(nz, axis=1)
    piv = W[np.arange(num), j]
    piv = np.where(anynz, piv, 1.0)
    Wn = W / piv[:, None]
    re = np.rint(Wn.real * SCALE).astype(np.int64)
    im = np.rint(Wn.imag * SCALE).astype(np.int64)
    h = re @ HASH_R1[:D] + im @ HASH_R2[:D]
    h = np.where(anynz, h, 0)
    h = np.where(h == 0, 1, h)   # avoid accidental 0
    h = np.where(anynz, h, 0)
    return h


def project_out(V, Q):
    """Projection of rows of V onto the orthogonal complement of the row space of Q (orthonormal rows)."""
    C = V @ Q.conj().T
    return V - C @ Q


def orthonormal_rows(A, tol=1e-10):
    """Orthonormal basis of the row space of A (complex), via SVD."""
    if A.shape[0] == 0:
        return A
    u, s, vh = np.linalg.svd(A, full_matrices=False)
    r = int((s > tol * max(1.0, s[0])).sum())
    return vh[:r]


def rank(A, tol=1e-9):
    if A.shape[0] == 0:
        return 0
    s = np.linalg.svd(A, compute_uv=False)
    return int((s > tol * max(1.0, s[0])).sum())


def log(msg, fh=None):
    print(msg, flush=True)
    if fh is not None:
        fh.write(msg + "\n")
        fh.flush()
