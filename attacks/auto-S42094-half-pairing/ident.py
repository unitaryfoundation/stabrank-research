"""IDENT test (05-h-frame.md): in the Hadamard frame, images of Psi_{n_1} (x) ... (x) Psi_{n_m}
are, up to a unit, P(t) with t = tan(pi/8) = sqrt2 - 1 and
  P_{a,nu}(x) = sum_u sigma_a(u) (-1)^{nu.u} x^{N_a(u)},  N_a(u) = sum_j n_j (a + E u)_j,
sigma_a(u) = (-i)^{N_a(u)} i^{l.u} (-1)^{q(u)} in Z[i].
Question: does P(t) = 0 force P = 0 as a polynomial (all coefficients vanish)?
Counts (E, l, q, a, nu) with P(t) = 0 and P != 0 ("accidental zeros").
Usage: ident.py n_1 n_2 ... n_m     (numpy)
"""
import itertools
import sys

import numpy as np

sys.path.insert(0, "attacks/auto-S42094-half-cost")
from half_cost import rref_subspaces, pivots, wht  # noqa: E402


def mul(x, y):
    z = np.zeros(4, dtype=np.int64)
    for i in range(4):
        for j in range(4):
            z[(i + j) % 4] += (1 if i + j < 4 else -1) * x[i] * y[j]
    return z


def main(ns):
    k = len(ns)
    W = sum(ns)
    tw = [np.array([1, 0, 0, 0])]
    t = np.array([-1, 1, 0, -1])                       # sqrt2 - 1 = -1 + w - w^3
    for _ in range(W):
        tw.append(mul(tw[-1], t))
    tw = np.array(tw)                                   # (W+1, 4)
    itw = np.stack([-tw[:, 2], -tw[:, 3], tw[:, 0], tw[:, 1]], axis=1)   # i * t^w
    nvec = np.array(ns)
    Nof = np.array([int(sum(nvec[j] for j in range(k) if y >> j & 1)) for y in range(1 << k)])
    total = accidental = zeros_poly = 0
    for d in range(k + 1):
        for E in rref_subspaces(k, d):
            P = pivots(E, k)
            freec = [j for j in range(k) if j not in P]
            U = np.arange(1 << d)
            Eu = np.zeros(1 << d, dtype=np.int64)
            for i in range(d):
                Eu ^= ((U >> i) & 1) * E[i]
            reps = np.zeros(1 << (k - d), dtype=np.int64)
            for s, j in enumerate(freec):
                reps |= ((np.arange(1 << (k - d)) >> s) & 1) << j
            N = Nof[reps[:, None] ^ Eu[None, :]]                         # (A, U)
            pairs = list(itertools.combinations(range(d), 2))
            Qm = np.arange(1 << len(pairs))
            Q = np.zeros((1 << len(pairs), 1 << d), dtype=np.int64)
            for s, (i, j) in enumerate(pairs):
                Q ^= ((Qm[:, None] >> s) & 1) * (((U >> i) & (U >> j)) & 1)[None, :]
            for l in range(1 << d):
                lu = np.array([bin(int(v & l)).count("1") for v in U], dtype=np.int64)
                e = (3 * N[None] + lu[None, None, :] + 2 * Q[:, None, :]) % 4   # (Q, A, U)
                re = (e == 0).astype(np.int64) - (e == 2)
                im = (e == 1).astype(np.int64) - (e == 3)
                Nb = np.broadcast_to(N[None], e.shape)
                ch = np.zeros((W + 1, 2) + e.shape, dtype=np.int64)
                for w in range(W + 1):
                    mask = Nb == w
                    ch[w, 0] = re * mask
                    ch[w, 1] = im * mask
                ch = wht(ch)                                             # C_w(a, nu)
                polyzero = np.all(ch == 0, axis=(0, 1))
                val = (np.tensordot(tw.T, ch[:, 0], axes=(1, 0))
                       + np.tensordot(itw.T, ch[:, 1], axes=(1, 0)))     # (4, Q, A, NU)
                tzero = np.all(val == 0, axis=0)
                total += tzero.size
                zeros_poly += int(polyzero.sum())
                accidental += int((tzero & ~polyzero).sum())
    print(f"n={tuple(ns)}: {total} (function, point) pairs, {zeros_poly} polynomial zeros, "
          f"{accidental} accidental zeros (P(t) = 0, P != 0)", flush=True)


if __name__ == "__main__":
    main([int(v) for v in sys.argv[1:]])
