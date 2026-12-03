"""Level lists minimising the Gram floor directly (README section 05).

Start from |0^c> on c qubits. At level d add e = (g (x)|0>_d + g (x)|1>_d)/sqrt2,
g a unit stabilizer state on qubits 1..d-1, chosen by hill climbing to minimise
lambda_min of the Gram matrix of the enlarged list, among candidates that pass
lemma 02.1 (closedness without enumeration). LSB convention as in greedy2.py.

Usage: greedy3.py m seed restarts steps
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from greedy2 import admissible, state  # noqa: E402
from tail2 import basis  # noqa: E402


def lam_with(sv, A, G):
    """lambda_min of the Gram of rows A (k x 2^n) plus e(g), e = (g,g)/sqrt2."""
    pts, val = sv
    row = (A[:, pts].conj() @ val) / np.sqrt(2)  # <a_i|e>
    k = len(G)
    H = np.empty((k + 1, k + 1), dtype=complex)
    H[:k, :k] = G
    H[:k, k] = row
    H[k, :k] = row.conj()
    H[k, k] = 1
    return np.linalg.eigvalsh(H)[0]


def climb(n, A, G, rng, steps):
    j = int(rng.integers(1, n + 1))
    while True:
        par = [rng.integers(2, size=(j, n)), rng.integers(2, size=n),
               rng.integers(2, size=j), np.triu(rng.integers(2, size=(j, j)))]
        sv = state(n, *par)
        if sv is not None:
            break
    best = lam_with(sv, A, G)
    for _ in range(steps):
        M, a, l, Q = [p.copy() for p in par]
        j = M.shape[0]
        mv = int(rng.integers(5))
        if j == 0 and mv in (0, 2, 3):
            mv = 4
        if mv == 0:
            M[rng.integers(j), rng.integers(n)] ^= 1
        elif mv == 1:
            a[rng.integers(n)] ^= 1
        elif mv == 2:
            l[rng.integers(j)] ^= 1
        elif mv == 3:
            p, q = sorted(rng.integers(j, size=2))
            Q[p, q] ^= 1
        elif rng.random() < 0.5 and j > 0:
            kk = rng.integers(j)
            M, l = np.delete(M, kk, 0), np.delete(l, kk)
            Q = np.delete(np.delete(Q, kk, 0), kk, 1)
        elif j < n:
            M = np.vstack([M, rng.integers(2, size=n)])
            l = np.append(l, rng.integers(2))
            Q = np.pad(Q, ((0, 1), (0, 1)))
            Q[:, -1] = rng.integers(2, size=len(Q))
        sv2 = state(n, M, a, l, Q)
        if sv2 is None:
            continue
        v = lam_with(sv2, A, G)
        if v <= best:
            par, sv, best = [M, a, l, Q], sv2, v
    return best, sv


NOCHECK = False


def main():
    global NOCHECK
    m, seed, restarts, steps = map(int, sys.argv[1:5])
    NOCHECK = len(sys.argv) > 5 and sys.argv[5] == "nocheck"  # level lists, closed or not
    rng = np.random.default_rng(seed)
    L = [np.array([1.0 + 0j, 0, 0, 0])]  # |00>
    for d in range(3, m + 1):
        n = d - 1
        A = np.array([np.concatenate([v, np.zeros(2 ** n - len(v))]) for v in L])
        G = A.conj() @ A.T
        U = basis(list(A))
        cands = sorted((climb(n, A, G, rng, steps) for _ in range(restarts)), key=lambda c: c[0])
        found = None
        for lam, (pts, val) in cands:
            g = np.zeros(2 ** n, dtype=complex)
            g[pts] = val
            e = np.concatenate([g, g]) / np.sqrt(2)
            if NOCHECK or admissible(e, U, d):
                found, jg = e, int(np.log2(len(pts)))
                break
        A = [np.concatenate([v, np.zeros(2 ** d - len(v))]) for v in A]
        if found is None:
            print(f"level {d}: none admissible", flush=True)
            L = A
            continue
        L = A + [found]
        B = np.array(L)
        lam = np.linalg.eigvalsh(B.conj() @ B.T)[0]
        k = len(L)
        print(f"level {d}: dim(g)={jg} k={k} lambda_min={lam:.4g} log2(1/lam)={-np.log2(lam):.3f} "
              f"exponent={-np.log2(lam) / np.log2(k):.3f}", flush=True)
        np.save(os.path.join(HERE, f"greedy3-m{d}-s{seed}.npy"), B)


if __name__ == "__main__":
    main()
