"""Exact stabilizer-fidelity tools for small n (agent A, run 9).

Every n-qubit stabilizer state is, up to a global phase,
    2^{-k/2} sum_{y in F_2^k} i^{l.y} (-1)^{q(y)} |t + yB>,
with B a basis (k x n) of a k-dim subspace U, t a coset shift, l in Z_4^k and
q a sum of monomials y_i y_j (i<j). We store, per k, the point-index table of
all affine k-subspaces and the phase table of all (l, q).

fidelities(f) returns max |<phi|f>|^2 / |f|^2 over all stabilizer states, and
the argmax. paulis(f) returns max over non-identity Paulis P of |<f|P|f>|/|f|^2.
"""
import itertools
import numpy as np


def subspaces(n, k):
    """All k-dim subspaces of F_2^n, as sorted tuples of basis vectors (ints)."""
    seen = {}
    if k == 0:
        return [()]
    vecs = range(1, 2 ** n)
    for basis in itertools.combinations(vecs, k):
        span = {0}
        for b in basis:
            span |= {s ^ b for s in span}
        if len(span) != 2 ** k:
            continue
        key = frozenset(span)
        if key not in seen:
            seen[key] = basis
    return list(seen.values())


def affine_tables(n):
    """dict k -> int array (A_k, 2^k) of point indices, one row per affine subspace."""
    tabs = {}
    for k in range(n + 1):
        rows = []
        for basis in subspaces(n, k):
            pts0 = []
            for y in range(2 ** k):
                x = 0
                for i in range(k):
                    if (y >> i) & 1:
                        x ^= basis[i]
                pts0.append(x)
            U = set(pts0)
            done = set()
            for t in range(2 ** n):
                if t in done:
                    continue
                coset = [t ^ p for p in pts0]
                done |= set(coset)
                rows.append(coset)
        tabs[k] = np.array(rows, dtype=np.int64).reshape(-1, 2 ** k)
    return tabs


def phase_table(k):
    """complex array (4^k * 2^C(k,2), 2^k) of phases i^{l.y} (-1)^{q(y)}."""
    if k == 0:
        return np.ones((1, 1), dtype=np.complex64)
    ys =np.array([[(y >> i) & 1 for i in range(k)] for y in range(2 ** k)], dtype=np.int64)
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    if pairs:
        mono = np.stack([ys[:, i] * ys[:, j] for i, j in pairs], axis=1)  # (2^k, P)
    else:
        mono = np.zeros((2 ** k, 0), dtype=np.int64)
    ls = np.array(list(itertools.product(range(4), repeat=k)), dtype=np.int64).reshape(-1, k)
    cs = np.array(list(itertools.product(range(2), repeat=len(pairs))), dtype=np.int64)
    cs = cs.reshape(2 ** len(pairs), len(pairs))
    lin = ls @ ys.T  # (4^k, 2^k)
    quad = cs @ mono.T  # (2^P, 2^k)
    e = ((lin[:, None, :] + 2 * quad[None, :, :]) % 4).astype(np.int8)
    e = e.reshape(-1, 2 ** k)
    table = np.array([1, 1j, -1, -1j], dtype=np.complex64)
    return table[e]


class Stab:
    def __init__(self, n):
        self.n = n
        self.aff = affine_tables(n)
        self.ph = {k: phase_table(k) for k in range(n + 1)}

    def count(self):
        return sum(self.aff[k].shape[0] * self.ph[k].shape[0] for k in range(self.n + 1))

    def overlaps_sq(self, f):
        """per k: array (A_k, P_k) of |<phi|f>|^2 (unnormalised f)."""
        out = {}
        for k in range(self.n + 1):
            vals = f[self.aff[k]]  # (A_k, 2^k)
            ov = vals @ self.ph[k].conj().T  # <phi|f> up to phase: sum conj(phase) f
            out[k] = (np.abs(ov) ** 2) / 2 ** k
        return out

    def fidelity(self, f):
        nf = float(np.vdot(f, f).real)
        best, arg = -1.0, None
        for k, o in self.overlaps_sq(f).items():
            i = int(np.argmax(o))
            if o.flat[i] > best:
                best = float(o.flat[i])
                arg = (k, i // o.shape[1], i % o.shape[1])
        return best / nf, arg

    def state(self, k, a, p):
        v = np.zeros(2 ** self.n, dtype=complex)
        v[self.aff[k][a]] = self.ph[k][p] / 2 ** (k / 2)
        return v


def wht(v):
    v = v.copy()
    h = 1
    while h < len(v):
        v = v.reshape(-1, 2, h)
        v = np.stack([v[:, 0, :] + v[:, 1, :], v[:, 0, :] - v[:, 1, :]], axis=1).reshape(-1)
        h *= 2
    return v


def pauli_max(f):
    """max over non-identity Paulis of |<f|P|f>| / <f|f>."""
    N = len(f)
    nf = float(np.vdot(f, f).real)
    idx = np.arange(N)
    best = 0.0
    for a in range(N):
        g = np.conj(f[idx ^ a]) * f
        s = np.abs(wht(g))
        if a == 0:
            s[0] = 0.0
        best = max(best, float(s.max()))
    return best / nf


if __name__ == "__main__":
    import sys
    n = int(sys.argv[1])
    S = Stab(n)
    print("n", n, "stabilizer states", S.count())
