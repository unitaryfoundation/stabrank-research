"""Symmetric weight of qubit-permutation orbits of stabilizer states.

For every n-qubit stabilizer state s (streamed, never stored) compute
  w(s) = ||Pi_sym s||^2,  d(s) = dim span{pi s : pi in S_n},
and the orbit capture ratio  cap/(F^n d)  with  cap = |<T^n|s>|^2 / w(s)
(the capture of T^n by the permutation-invariant span, since T^n is symmetric).
Reports min d*w over states with w > 0 and max of the capture ratio.

Usage: orbit_weight.py NMAX
"""
import itertools
import sys

import numpy as np


def rref_bases(n, k):
    """All k x n reduced row echelon matrices over F_2, with pivot lists."""
    for piv in itertools.combinations(range(n), k):
        free = [(r, c) for r in range(k) for c in range(n)
                if c > piv[r] and c not in piv]
        for bits in itertools.product((0, 1), repeat=len(free)):
            B = np.zeros((k, n), dtype=np.int64)
            for r in range(k):
                B[r, piv[r]] = 1
            for (r, c), b in zip(free, bits):
                B[r, c] = b
            yield B, piv


def phase_blocks(k):
    """Blocks of phase vectors i^(l.y + 2 q(y)) on F_2^k: one block per (l, m),
    all quadratic cross terms Q at once (at most 2^C(k,2) rows)."""
    Y = np.array(list(itertools.product((0, 1), repeat=k)), dtype=np.int64)
    if k == 0:
        yield np.ones((1, 1), dtype=complex)
        return
    pairs = list(itertools.combinations(range(k), 2))
    Qs = np.array(list(itertools.product((0, 1), repeat=len(pairs))),
                  dtype=np.int64) if pairs else np.zeros((1, 0), dtype=np.int64)
    cross = np.stack([Y[:, i] * Y[:, j] for i, j in pairs], axis=1) if pairs \
        else np.zeros((len(Y), 0), dtype=np.int64)
    qv = Qs @ cross.T                           # (#Q, 2^k)
    for l in itertools.product((0, 1), repeat=k):
        lin4 = Y @ np.array(l)
        for m in itertools.product((0, 1), repeat=k):
            lin2 = Y @ np.array(m)
            yield (1j) ** ((lin4 + 2 * lin2 + 2 * qv) % 4)


def states(n):
    """Yield batches of n-qubit stabilizer state vectors (complex128)."""
    for k in range(n + 1):
        Y = np.array(list(itertools.product((0, 1), repeat=k)), dtype=np.int64)
        for B, piv in rref_bases(n, k):
            nonpiv = [c for c in range(n) if c not in piv]
            span = (Y @ B) % 2 if k else np.zeros((1, n), dtype=np.int64)
            for vb in itertools.product((0, 1), repeat=n - k):
                v = np.zeros(n, dtype=np.int64)
                v[nonpiv] = vb
                pts = (span + v) % 2
                idx = pts @ (1 << np.arange(n - 1, -1, -1))
                for ph in phase_blocks(k):
                    vec = np.zeros((len(ph), 2 ** n), dtype=complex)
                    vec[:, idx] = ph / np.sqrt(len(idx))
                    yield vec


def perm_indices(n):
    out = []
    xs = np.arange(2 ** n)
    bits = (xs[:, None] >> np.arange(n - 1, -1, -1)) & 1
    for p in itertools.permutations(range(n)):
        pb = bits[:, list(p)]
        out.append(pb @ (1 << np.arange(n - 1, -1, -1)))
    return np.array(out)                       # (n!, 2^n)


def run(n):
    F = np.cos(np.pi / 8) ** 2
    tq = np.array([1, np.exp(1j * np.pi / 4)]) / np.sqrt(2)
    T = np.array([1.0 + 0j])
    for _ in range(n):
        T = np.kron(T, tq)
    P = perm_indices(n)
    count = 0
    best_dw, best_ratio, viol, examples = np.inf, 0.0, 0, []
    for vec in states(n):
        O = vec[:, P]                           # (b, n!, 2^n)
        sym = O.mean(axis=1)
        w = np.sum(np.abs(sym) ** 2, axis=1)
        d = np.linalg.matrix_rank(O, tol=1e-7)
        ok = w > 1e-10
        count += len(vec)
        if not ok.any():
            continue
        dw = d[ok] * w[ok]
        best_dw = min(best_dw, dw.min())
        bad = np.where(dw < 1 - 1e-9)[0]
        viol += len(bad)
        for b in bad[:max(0, 5 - len(examples))]:
            examples.append((float(dw[b]), int(d[ok][b])))
        cap = np.abs(vec[ok] @ T.conj()) ** 2 / w[ok]
        best_ratio = max(best_ratio, (cap / (F ** n * d[ok])).max())
    print(f"n={n} states={count} min d*w={best_dw:.6f} violations={viol} "
          f"max cap/(F^n d)={best_ratio:.6f} examples={examples}", flush=True)


if __name__ == "__main__":
    for n in range(1, int(sys.argv[1]) + 1):
        run(n)
    print("done", flush=True)
