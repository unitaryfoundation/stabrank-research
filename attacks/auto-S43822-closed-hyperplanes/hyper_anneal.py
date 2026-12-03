"""Anneal over hyperplane lists of 2^n - 1 product stabilizer states, keeping
only lists that are closed against ALL n-qubit stabilizer states.

The span of an independent list of 2^n - 1 states is omega^perp, so the list is
closed iff exactly 2^n - 1 stabilizer states are orthogonal to omega. That test
is one inner product per stabilizer state; supports are cached and phases are
streamed in chunks, so no list of all stabilizer states is ever stored.

Objective: minimise lambda_min of the Gram matrix (IN-SPAN exponent of a
closed list, S44900 part 1).

Usage: hyper_anneal.py n steps restarts seed
"""
import itertools
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from nested import phase_table, stream_supports  # noqa: E402

S = 2 ** -0.5
RAYS = np.array([[1, 0], [0, 1], [S, S], [S, -S], [S, 1j * S], [S, -1j * S]])
LET = "01+-ij"
IPOW = np.array([1, 1j, -1, -1j])


def products(n):
    P = np.ones((1, 1), dtype=complex)
    for _ in range(n):
        P = np.einsum("ia,jb->ijab", P, RAYS).reshape(P.shape[0] * 6, -1)
    return P


class Stab:
    def __init__(self, n):
        self.sup = list(stream_supports(n))
        self.tab = {r: phase_table(r) for r in range(n + 1)}

    def orth_count(self, w, cap):
        """Number of stabilizer states s with |<s|w>| < 1e-9 (stops above cap)."""
        c = 0
        for r, idx in self.sup:
            E = self.tab[r]
            wi = w[idx]
            if not np.any(np.abs(wi) > 1e-12):
                c += len(E)
            else:
                for s in range(0, len(E), 1 << 15):
                    ov = IPOW[E[s:s + (1 << 15)]].conj() @ wi
                    c += int((np.abs(ov) < 1e-9).sum())
            if c > cap:
                return c
        return c


def normal(A):
    _, sv, Vh = np.linalg.svd(A)
    if sv[-1] < 1e-9:
        return None
    return Vh[-1].conj()


def lam(A):
    return np.linalg.eigvalsh(A.conj() @ A.T)[0]


def word(i, n):
    return "".join(LET[(i // 6 ** (n - 1 - q)) % 6] for q in range(n))


def main():
    n, steps, R, seed = map(int, sys.argv[1:5])
    rng = np.random.default_rng(seed)
    P = products(n)
    N, k = len(P), 2 ** n - 1
    st = Stab(n)
    best_all = (1.0, None)
    for rs in range(R):
        tries = full = 0
        while True:
            tries += 1
            idx = list(rng.choice(N, k, replace=False))
            w = normal(P[idx])
            if w is None or int((np.abs(P.conj() @ w) < 1e-9).sum()) != k:
                continue
            full += 1
            if st.orth_count(w, k) == k:
                break
            if full % 20 == 0:
                print(f"  init: {tries} draws, {full} product-closed, none fully closed yet", flush=True)
        print(f"  init: closed start after {tries} draws ({full} full checks)", flush=True)
        cur = lam(P[idx])
        best = (cur, list(idx))
        for t in range(steps):
            if t % 250 == 0 and n >= 5:
                print(f"  step {t}: best log2(1/lam)={-np.log2(best[0]):.3f} "
                      f"words={' '.join(word(i, n) for i in best[1])}", flush=True)
            T = 0.7 * (1 - t / steps) + 1e-3
            new = list(idx)
            new[rng.integers(k)] = int(rng.integers(N))
            if len(set(new)) < k:
                continue
            A = P[new]
            l = lam(A)
            if l < 1e-12:
                continue
            d = np.log2(cur) - np.log2(l)
            if not (d > 0 or rng.random() < np.exp(d / T)):
                continue
            w = normal(A)
            if w is None or int((np.abs(P.conj() @ w) < 1e-9).sum()) != k:
                continue
            if st.orth_count(w, k) != k:
                continue
            idx, cur = new, l
            if cur < best[0]:
                best = (cur, list(idx))
        print(f"restart {rs}: lambda={best[0]:.4g} log2(1/lam)={-np.log2(best[0]):.3f} "
              f"exponent={-np.log2(best[0]) / np.log2(k):.3f}", flush=True)
        if best[0] < best_all[0]:
            best_all = best
    words = [word(i, n) for i in best_all[1]]
    print(f"BEST n={n} k={k} lambda={best_all[0]:.6g} log2(1/lam)={-np.log2(best_all[0]):.3f} "
          f"exponent={-np.log2(best_all[0]) / np.log2(k):.3f}", flush=True)
    print("words:", " ".join(words), flush=True)


if __name__ == "__main__":
    main()
