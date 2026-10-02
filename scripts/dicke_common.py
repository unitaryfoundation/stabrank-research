"""Common tools for the Dicke-state computations (route D1, round 4-D).

States on F_2^n are complex vectors of length 2^n indexed by x = sum x_i 2^i.  Stabilizer states are represented
as (points, phases): 1_A i^{phi}, normalised as 2^{-d/2} only when needed (chi and residuals are scale-free).
"""
import itertools
import numpy as np

I4 = np.array([1, 1j, -1, -1j])


def weights(n):
    x = np.arange(1 << n)
    w = np.zeros(1 << n, dtype=np.int64)
    for i in range(n):
        w += (x >> i) & 1
    return w


def dicke(n, k):
    v = np.zeros(1 << n, dtype=np.complex128)
    v[weights(n) == k] = 1
    return v


def e2(n):
    """e_2(x) = C(|x|,2) mod 2 as a vector."""
    w = weights(n)
    return (w * (w - 1) // 2) % 2


def sub_weight(n, S):
    x = np.arange(1 << n)
    w = np.zeros(1 << n, dtype=np.int64)
    for i in S:
        w += (x >> i) & 1
    return w


def indicator(n, cond):
    v = np.zeros(1 << n, dtype=np.complex128)
    v[cond] = 1
    return v


class Term:
    """One stabilizer term c * 1_A * i^phi, stored as a dense vector plus metadata (support size, description)."""

    def __init__(self, vec, desc=""):
        self.vec = np.asarray(vec, dtype=np.complex128)
        self.desc = desc


def is_stabilizer(vec, n, tol=1e-9):
    """Check that a dense vector is proportional to a stabilizer state: support affine, phases 4th roots (after
    dividing by one amplitude), and phase exponent in RM(1,d) + 2 RM(2,d) in affine coordinates."""
    supp = np.flatnonzero(np.abs(vec) > tol)
    if len(supp) == 0:
        return False
    a0 = int(supp[0])
    S = set(int(s) for s in supp)
    # affine closure: for x,y,z in A, x^y^z in A (size power of 2 + closure under x^y^a0)
    if len(S) & (len(S) - 1):
        return False
    for y in list(S)[:64]:
        for z in list(S)[:64]:
            if (y ^ z ^ a0) not in S:
                return False
    amp = vec[supp] / vec[a0]
    if np.abs(np.abs(amp) - 1).max() > 1e-7:
        return False
    ang = np.angle(amp) / (np.pi / 2)
    rr = np.round(ang)
    if np.abs(ang - rr).max() > 1e-7:
        return False
    phi = (rr.astype(np.int64)) % 4
    # coordinates
    basis = []
    span = {0}
    for y in supp:
        v = int(y) ^ a0
        if v not in span:
            basis.append(v)
            span = span | {s ^ v for s in span}
    d = len(basis)
    coord = {}
    for bits in range(1 << d):
        v = 0
        for i in range(d):
            if (bits >> i) & 1:
                v ^= basis[i]
        coord[v ^ a0] = bits
    Z = np.array([[(coord[int(y)] >> i) & 1 for i in range(d)] for y in supp], dtype=np.int64)
    F1 = np.concatenate([np.ones((len(supp), 1), np.int64), Z], axis=1)
    quad = [Z[:, i] * Z[:, j] for i, j in itertools.combinations(range(d), 2)]
    F2 = np.concatenate([F1] + ([np.stack(quad, axis=1)] if quad else []), axis=1)
    # first digit affine?
    a = phi % 2
    sol = gf2_solve(F1 % 2, a)
    if sol is None:
        return False
    q = ((phi - (F1 @ sol) % 2) % 4)
    if (q % 2).any():
        return False
    return gf2_solve(F2 % 2, q // 2) is not None


def gf2_solve(A, b):
    """one solution of A x = b over GF(2), or None."""
    A = (np.asarray(A) % 2).astype(np.uint8)
    b = (np.asarray(b) % 2).astype(np.uint8)
    M = np.concatenate([A, b[:, None]], axis=1)
    rows, cols = A.shape
    r = 0
    piv = []
    for c in range(cols):
        p = None
        for i in range(r, rows):
            if M[i, c]:
                p = i
                break
        if p is None:
            continue
        M[[r, p]] = M[[p, r]]
        for i in range(rows):
            if i != r and M[i, c]:
                M[i] ^= M[r]
        piv.append(c)
        r += 1
        if r == rows:
            break
    if (M[r:, -1] != 0).any():
        return None
    x = np.zeros(cols, dtype=np.uint8)
    for i, c in enumerate(piv):
        x[c] = M[i, -1]
    return x


def fidelity_bound_state(n):
    """F(D^n_2) (n >= 6): 225/(32 C(n,2)); for n=4,5: 3/4, 5/8 (from dicke_fidelity.py)."""
    C = n * (n - 1) // 2
    return {4: 0.75, 5: 0.625}.get(n, 225 / (32 * C))


def check_decomposition(n, terms, target, tol=1e-9):
    """Return (residual, all_stabilizer) for target = sum of term vectors."""
    v = sum(t.vec for t in terms)
    res = np.linalg.norm(v - target)
    ok = all(is_stabilizer(t.vec, n, tol) for t in terms)
    return res, ok
