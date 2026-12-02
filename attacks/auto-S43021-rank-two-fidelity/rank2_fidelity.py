"""Fidelity floor of rank-2 vectors in normal form g = cos(a)|0^d> + e^{ib} sin(a)|+^d>.

For d = 1..DMAX, enumerate every d-qubit stabilizer state phi (affine support
t + R F_2^k, phase i^{l.y} (-1)^{q(y)}), record the pair
  (A, B) = (<phi|0^d>, <phi|+^d>),
deduplicate, and minimise G_d(a, b) = max_phi |cos a A + e^{ib} sin a B|^2 / ||g||^2
over the sphere.  Prints the minimum, the minimiser and the attaining states.

usage: script.py DMAX
"""
import itertools
import sys

import numpy as np
from scipy.optimize import minimize


def rref_subspaces(d, k):
    """All k-dim subspaces of F_2^d, as d x k basis matrices (columns), via RREF."""
    out = []
    for pivots in itertools.combinations(range(d), k):
        free = [(r, c) for c in range(k) for r in range(d)
                if r > pivots[c] and r not in pivots]
        for bits in itertools.product((0, 1), repeat=len(free)):
            M = np.zeros((d, k), dtype=np.int64)
            for c, p in enumerate(pivots):
                M[p, c] = 1
            for (r, c), v in zip(free, bits):
                M[r, c] = v
            out.append(M)
    return out


def phase_sums(k):
    """Distinct values of sum_y i^{l.y} (-1)^{q(y)} over all phase functions on F_2^k."""
    if k == 0:
        return [1.0 + 0j]
    Y = np.array(list(itertools.product((0, 1), repeat=k)), dtype=np.int64).reshape(-1, k)
    pairs = [(i, j) for i in range(k) for j in range(i + 1, k)]
    if pairs:
        PP = np.array([Y[:, i] * Y[:, j] for (i, j) in pairs], dtype=np.int64)
        Qs = np.array(list(itertools.product((0, 1), repeat=len(pairs))), dtype=np.int64)
        quad = (Qs @ PP) % 2
    else:
        quad = np.zeros((1, len(Y)), dtype=np.int64)
    vals = set()
    for l in itertools.product((0, 1), repeat=k):
        lin4 = (Y @ np.array(l, dtype=np.int64)) % 4 if k else np.zeros(1, dtype=np.int64)
        for c in itertools.product((0, 1), repeat=k):
            lin2 = Y @ np.array(c, dtype=np.int64) if k else np.zeros(1, dtype=np.int64)
            ph = (1j) ** lin4 * (-1.0) ** ((quad + lin2) % 2)
            for s in ph.sum(axis=1):
                vals.add((round(s.real, 9), round(s.imag, 9)))
    return [complex(a, b) for a, b in vals]


def pairs_for(d):
    seen = {}
    for k in range(d + 1):
        sums = phase_sums(k)
        # the pair depends on the subspace only through k, so one subspace suffices
        for R in rref_subspaces(d, k)[:1]:
            # coset of 0 (t = 0): amplitude at x = 0 is phase(y=0) = 1
            for s in sums:
                A = 2.0 ** (-k / 2)                       # <phi|0^d>, real 2^{-k/2}
                B = 2.0 ** (-(d + k) / 2) * np.conj(s)    # <phi|+^d>
                key = (round(A, 9), round(B.real, 9), round(B.imag, 9))
                seen[key] = (A, B)
            # cosets t not in V (2^{d-k}-1 of them): <phi|0^d> = 0
            if k < d:
                for s in sums:
                    B = 2.0 ** (-(d + k) / 2) * np.conj(s)
                    key = (0.0, round(B.real, 9), round(B.imag, 9))
                    seen[key] = (0.0, B)
    P = np.array(list(seen.values()), dtype=complex)
    return P


def G(x, P, t):
    a, b = x
    c0, c1 = np.cos(a), np.exp(1j * b) * np.sin(a)
    num = np.abs(c0 * P[:, 0] + c1 * P[:, 1]) ** 2
    den = c0 ** 2 + np.sin(a) ** 2 + 2 * t * np.cos(a) * np.sin(a) * np.cos(b)
    return num.max() / den


def main():
    dmax = int(sys.argv[1])
    for d in range(1, dmax + 1):
        P = pairs_for(d)
        t = 2.0 ** (-d / 2)
        best = (9.0, None)
        for a in np.linspace(0.01, np.pi / 2 - 0.01, 120):
            for b in np.linspace(0, 2 * np.pi, 240, endpoint=False):
                v = G((a, b), P, t)
                if v < best[0]:
                    best = (v, (a, b))
        res = minimize(G, best[1], args=(P, t), method="Nelder-Mead",
                       options={"xatol": 1e-12, "fatol": 1e-14, "maxiter": 20000})
        a, b = res.x
        z = np.exp(1j * b) * np.tan(a)
        c0, c1 = np.cos(a), np.exp(1j * b) * np.sin(a)
        num = np.abs(c0 * P[:, 0] + c1 * P[:, 1]) ** 2
        den = 1 + 2 * t * np.cos(a) * np.sin(a) * np.cos(b)
        top = np.sort(num / den)[::-1][:6]
        print(f"d={d} pairs={len(P)} min G={res.fun:.10f} 1/minG={1/res.fun:.8f} "
              f"z=|{abs(z):.8f}| arg/pi={np.angle(z)/np.pi:.8f} top={np.round(top, 8)} "
              f"bound(1-t)/2={(1-t)/2:.6f}", flush=True)


if __name__ == "__main__":
    main()
