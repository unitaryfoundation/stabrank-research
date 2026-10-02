"""R16 common machinery: the 2-block stabilizer dictionary for Sym_m and a fast
correlation transform.

An atom is  a_{B,K}(x) = K(|x & B|, |x & ~B|)  for a subset B of [m] with |B| = b1 and a
kernel K on {0..b1} x {0..b2}, b2 = m - b1, of the form

    K(n1,n2) = f(n1) g(n2) (-1)^{e n1 n2} * 1[n1+n2 = eps mod 2]

with f, g symmetric stabilizer states on b1, b2 qubits (r16_symstab.sym_states),
e in {0,1} and the parity restriction optional.  Each such a_{B,K} is a stabilizer
state: the support is affine (product of affine supports, intersected with an affine
parity condition), and the phase is i^{linear} (-1)^{quadratic} because n1 n2 =
sum_{i in B, j notin B} x_i x_j is an F_2-quadratic form and C(n,2) = e_2(x_B).

Correlations with all atoms at once.  With z1 = exp(2 pi i/(b1+1)), z2 = exp(2 pi i/(b2+1)),

    <a_{B,K}, v> = (1/((b1+1)(b2+1))) sum_{a1,a2} Khat(a1,a2) Psi_{a1,a2}(B),
    Khat(a1,a2)  = sum_{n1,n2} conj(K(n1,n2)) z1^{-a1 n1} z2^{-a2 n2},
    Psi_{a1,a2}(B) = sum_x v(x) z1^{a1 |x&B|} z2^{a2 |x&~B|},

and Psi is a tensor-product (butterfly) transform of v, O(m 2^m) per (a1,a2).  All
factors have modulus 1, so there is no cancellation blow-up.
"""
import itertools
import math
import sys

import numpy as np

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from r16_symstab import sym_states, ray_key


def weights(m):
    x = np.arange(1 << m)
    w = np.zeros(1 << m, dtype=np.int64)
    for i in range(m):
        w += (x >> i) & 1
    return w


def dicke_onb(m):
    w = weights(m)
    B = np.zeros((m + 1, 1 << m), dtype=np.complex128)
    for k in range(m + 1):
        B[k, w == k] = 1.0
        B[k] /= np.linalg.norm(B[k])
    return B


def kernels(b1, b2):
    """All 2-block kernels, deduped by ray.  Returns (K, desc) with K of shape
    (nk, b1+1, b2+1)."""
    F1 = sym_states(b1)[0] if b1 > 0 else np.ones((1, 1), dtype=np.complex128)
    F2 = sym_states(b2)[0] if b2 > 0 else np.ones((1, 1), dtype=np.complex128)
    n1 = np.arange(b1 + 1)[:, None]
    n2 = np.arange(b2 + 1)[None, :]
    cross = [np.ones((b1 + 1, b2 + 1)), (-1.0) ** (n1 * n2)]
    pars = [np.ones((b1 + 1, b2 + 1)), ((n1 + n2) % 2 == 0) * 1.0, ((n1 + n2) % 2 == 1) * 1.0]
    out, desc, seen = [], [], set()
    for i1, f in enumerate(F1):
        for i2, g in enumerate(F2):
            base = f[:, None] * g[None, :]
            for ie, C in enumerate(cross):
                for ip, Pm in enumerate(pars):
                    K = base * C * Pm
                    if np.abs(K).max() < 1e-9:
                        continue
                    k = ray_key(K.ravel())
                    if k in seen:
                        continue
                    seen.add(k)
                    out.append(K.astype(np.complex128))
                    desc.append((b1, i1, i2, ie, ip))
    return np.array(out), desc


class Dict2:
    """The 2-block dictionary on m qubits: block sizes b1 = 0 .. m//2."""

    def __init__(self, m, bsizes=None):
        self.m = m
        self.w = weights(m)
        self.bsizes = bsizes if bsizes is not None else list(range(0, m // 2 + 1))
        self.K = {}
        self.kdesc = {}
        self.Khat = {}
        self.norms = {}
        self.subsets = {}
        for b1 in self.bsizes:
            b2 = m - b1
            K, kd = kernels(b1, b2)
            self.K[b1] = K
            self.kdesc[b1] = kd
            P1, P2 = b1 + 1, b2 + 1
            z1 = np.exp(-2j * np.pi / P1) ** np.outer(np.arange(P1), np.arange(P1))
            z2 = np.exp(-2j * np.pi / P2) ** np.outer(np.arange(P2), np.arange(P2))
            # Khat[a1,a2] = sum conj(K[n1,n2]) z1^{-a1 n1} z2^{-a2 n2}
            self.Khat[b1] = np.einsum("an,knl,bl->kab", z1, K.conj(), z2).reshape(len(K), P1 * P2)
            cb1 = np.array([float(math.comb(b1, i)) for i in range(P1)])
            cb2 = np.array([float(math.comb(b2, i)) for i in range(P2)])
            self.norms[b1] = np.sqrt(np.einsum("knl,n,l->k", np.abs(K) ** 2, cb1, cb2))
            # subsets B with |B| = b1 (for b1 == m - b1 keep only those containing bit 0)
            idx = np.flatnonzero(self.w == b1)
            if b1 * 2 == m and b1 > 0:
                idx = idx[(idx & 1).astype(bool)]
            self.subsets[b1] = idx
        self.counts = {b1: (len(self.K[b1]), len(self.subsets[b1])) for b1 in self.bsizes}
        self.total = sum(a * b for a, b in self.counts.values())

    def psi(self, v, b1):
        """Psi[(a1,a2), B] for all B (length 2^m)."""
        m = self.m
        b2 = m - b1
        P1, P2 = b1 + 1, b2 + 1
        a1 = np.repeat(np.arange(P1), P2)
        a2 = np.tile(np.arange(P2), P1)
        u1 = np.exp(2j * np.pi * a1 / P1)      # z1^{a1}
        u2 = np.exp(2j * np.pi * a2 / P2)
        P = P1 * P2
        # C[p, Bi, xi]: Bi=1 -> u1^xi ; Bi=0 -> u2^xi
        C = np.empty((P, 2, 2), dtype=np.complex128)
        C[:, 1, 0] = 1.0
        C[:, 1, 1] = u1
        C[:, 0, 0] = 1.0
        C[:, 0, 1] = u2
        A = np.broadcast_to(np.asarray(v, dtype=np.complex128).reshape((1,) + (2,) * m),
                            (P,) + (2,) * m).copy()
        for i in range(m):
            # contract axis i+1 of A with C[:, :, x]
            A = np.moveaxis(A, i + 1, -1)
            A = np.einsum("pij,p...j->p...i", C, A)
            A = np.moveaxis(A, -1, i + 1)
        return A.reshape(P, -1)

    def corr(self, v, normalise=True):
        """Returns {b1: array (nk, nB) of <a,v> (divided by ||a|| if normalise)}."""
        out = {}
        for b1 in self.bsizes:
            Psi = self.psi(v, b1)[:, self.subsets[b1]]
            P1, P2 = b1 + 1, self.m - b1 + 1
            c = (self.Khat[b1] @ Psi) / (P1 * P2)
            if normalise:
                c = c / self.norms[b1][:, None]
            out[b1] = c
        return out

    def atom(self, b1, ki, bi):
        """Dense vector of the atom (b1, kernel ki, subset index bi)."""
        m = self.m
        B = int(self.subsets[b1][bi])
        x = np.arange(1 << m)
        n1 = np.zeros(1 << m, dtype=np.int64)
        for i in range(m):
            if (B >> i) & 1:
                n1 += (x >> i) & 1
        n2 = self.w - n1
        return self.K[b1][ki][n1, n2]

    def atom_norm(self, b1, ki):
        return self.norms[b1][ki]


def onb(M, tol=1e-10):
    """Orthonormal basis of the row space of M."""
    if len(M) == 0:
        return np.zeros((0, M.shape[1] if M.ndim == 2 else 0), dtype=np.complex128)
    U, s, Vh = np.linalg.svd(np.asarray(M), full_matrices=False)
    return Vh[s > tol * max(1.0, s[0])]


def residual_basis(S, T):
    """Orthonormal basis of P_{span(S)^perp} rowspace(T)."""
    Q = onb(S) if len(S) else np.zeros((0, T.shape[1]), dtype=np.complex128)
    R = T - (T @ Q.conj().T) @ Q if len(Q) else T
    return onb(R, tol=1e-9)


def spans(S, T, tol=1e-8):
    Q = onb(S) if len(S) else np.zeros((0, T.shape[1]), dtype=np.complex128)
    R = T - (T @ Q.conj().T) @ Q if len(Q) else T
    return float(np.abs(R).max()) < tol
