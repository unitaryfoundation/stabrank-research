"""Shared utilities for stress-testing nonclassical quadratic phases over F_2.

Canonical form:
  Q(z) = alpha + (1/2)*((M(z)+L(z)) mod 2) + (1/4)*sum_a d_a z_a   (mod 1)
with M(z) = sum_{a<b} m_ab z_a z_b (mod 2), L(z) = sum_a l_a z_a (mod 2).
We represent Q(z) = alpha + k(z)/4 mod 1 with the EXACT integer
  k(z) = ( 2*((M+L) mod 2) + sum_a d_a z_a ) mod 4,
so all algebra on canonical values is exact integer arithmetic.
Phase function f_Q(z) = exp(2 pi i Q(z)) = e(alpha) * i^{k(z)}.

B(Q): symmetric F_2 matrix with off-diagonal m_ab, diagonal d_a.
rho(Q) = rank_{F_2} B(Q).
"""
import numpy as np

I4 = np.array([1, 1j, -1, -1j], dtype=np.complex128)  # i^k lookup


def all_z(n):
    """(2^n, n) uint8 array; row index z has bit a of z in column a (LSB = var 0)."""
    return ((np.arange(1 << n)[:, None] >> np.arange(n)[None, :]) & 1).astype(np.int64)


class Q:
    __slots__ = ("n", "alpha", "m", "l", "d")

    def __init__(self, n, alpha, m, l, d):
        self.n = n
        self.alpha = float(alpha) % 1.0
        self.m = np.triu(np.asarray(m, dtype=np.int64) % 2, 1)  # strict upper
        self.l = np.asarray(l, dtype=np.int64) % 2
        self.d = np.asarray(d, dtype=np.int64) % 2


def rand_Q(rng, n, classical=False, rand_alpha=True):
    m = np.triu(rng.integers(0, 2, (n, n)), 1)
    l = rng.integers(0, 2, n)
    d = np.zeros(n, dtype=np.int64) if classical else rng.integers(0, 2, n)
    alpha = rng.random() if rand_alpha else 0.0
    return Q(n, alpha, m, l, d)


def kvals(q, Z):
    """Exact integer k(z) mod 4 for all rows z of Z."""
    quad = ((Z @ q.m) * Z).sum(axis=1) % 2
    lin = (Z @ q.l) % 2
    nl = Z @ q.d  # genuine integer weight  sum_a d_a z_a
    return (2 * ((quad + lin) % 2) + nl) % 4


def fvals(q, Z):
    return np.exp(2j * np.pi * q.alpha) * I4[kvals(q, Z)]


def B_of(q):
    B = (q.m + q.m.T) % 2
    B[np.diag_indices(q.n)] = q.d
    return B


def gf2_rank(B):
    A = (np.array(B, dtype=np.int64) % 2).copy()
    rows, cols = A.shape
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if A[i, c]:
                piv = i
                break
        if piv is None:
            continue
        A[[r, piv]] = A[[piv, r]]
        for i in range(rows):
            if i != r and A[i, c]:
                A[i] ^= A[r]
        r += 1
    return r


def gf2_rowspace_masks(B):
    """Row space of B as a sorted array of bitmask ints (bit a <-> column a)."""
    n = B.shape[0]
    masks = []
    for i in range(n):
        m = 0
        for a in range(n):
            if B[i, a]:
                m |= 1 << a
        masks.append(m)
    # gaussian elimination on bitmasks
    basis = []
    for m in masks:
        for b in basis:
            m = min(m, m ^ b)
        if m:
            basis.append(m)
            basis.sort(reverse=True)
    span = np.array([0], dtype=np.int64)
    for b in basis:
        span = np.concatenate([span, span ^ b])
    return np.sort(span), len(basis)


def fwht(a):
    """Unnormalized Walsh-Hadamard: out[alpha] = sum_z (-1)^{<alpha,z>} a[z]."""
    a = np.array(a, dtype=np.complex128).copy()
    N = a.shape[0]
    h = 1
    while h < N:
        a = a.reshape(-1, 2, h)
        x = a[:, 0, :].copy()
        y = a[:, 1, :].copy()
        a[:, 0, :] = x + y
        a[:, 1, :] = x - y
        a = a.reshape(-1)
        h *= 2
    return a


def fit_canonical(n, kv):
    """Given exact integer values kv (mod 4) of 4*(Q - alpha) on all of F_2^n
    (in the all_z ordering), recover (m, l, d) by finite differences and verify
    the reconstruction reproduces kv EXACTLY.  Returns (m, l, d, ok)."""
    kv = np.asarray(kv, dtype=np.int64) % 4
    assert kv[0] == 0, "kv[0] must be 0 (constant absorbed into alpha)"
    d = np.zeros(n, dtype=np.int64)
    l = np.zeros(n, dtype=np.int64)
    m = np.zeros((n, n), dtype=np.int64)
    ok = True
    for a in range(n):
        t = kv[1 << a] % 4  # = (2 l_a + d_a) mod 4
        d[a] = t & 1
        l[a] = ((t - d[a]) // 2) & 1
    for a in range(n):
        for b in range(a + 1, n):
            v = (kv[(1 << a) | (1 << b)] - kv[1 << a] - kv[1 << b]) % 4
            if v not in (0, 2):
                ok = False
                v = v % 2  # can't be canonical; flag
            m[a, b] = v // 2
    qfit = Q(n, 0.0, m, l, d)
    Z = all_z(n)
    if not np.array_equal(kvals(qfit, Z), kv):
        ok = False
    return m, l, d, ok


def canonical_add(q1, q2):
    """Canonical addition with the carry rule: d''=d^d', l''=l^l'^(d&d')."""
    n = q1.n
    return Q(n, q1.alpha + q2.alpha,
             (q1.m + q2.m) % 2,
             (q1.l + q2.l + (q1.d & q2.d)) % 2,
             (q1.d + q2.d) % 2)


def canonical_neg(q):
    """-Q mod 1: -(k/4) = ((4-k) mod 4)/4;  -d_a z_a/4 = (2+1)d_a z_a/4 =>
    d stays, l gets extra d;  -(m,l)/2 => m,l stay (order 2)."""
    return Q(q.n, -q.alpha, q.m, (q.l + q.d) % 2, q.d)


def canonical_sub(q1, q2):
    return canonical_add(q1, canonical_neg(q2))
