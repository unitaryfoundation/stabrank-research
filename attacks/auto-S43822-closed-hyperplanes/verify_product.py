"""Verify a product-word list: full closedness over every n-qubit stabilizer
state (streamed), the Gram floor, and the IN-FID ratio of S44900.

Words use the letters 0 1 + - i j for |0>,|1>,|+>,|->,|+i>,|-i>, qubit 1 first.
Usage: verify_product.py n idx1,idx2,...   (indices into inspan_search.products(n))
   or: verify_product.py n @file           (one word per line)
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from nested import closedness, phase_table  # noqa: E402

S = 2 ** -0.5
RAYS = np.array([[1, 0], [0, 1], [S, S], [S, -S], [S, 1j * S], [S, -1j * S]])
LET = "01+-ij"


def word_state(w):
    v = np.ones(1, dtype=complex)
    for c in w:
        v = np.kron(v, RAYS[LET.index(c)])
    return v


def main():
    n = int(sys.argv[1])
    arg = sys.argv[2]
    if arg.startswith("@"):
        words = [l.strip() for l in open(arg[1:]) if l.strip() and not l.startswith("#")]
    else:
        words = []
        for i in map(int, arg.split(",")):
            w = ""
            for _ in range(n):
                w = LET[i % 6] + w
                i //= 6
            words.append(w)
    print("words:", " ".join(words), flush=True)
    A = np.array([word_state(w) for w in words])
    G = A.conj() @ A.T
    ev, V = np.linalg.eigh(G)
    k = len(words)
    print(f"k={k} lambda_min={ev[0]:.6g} log2(1/lam)={-np.log2(ev[0]):.3f} "
          f"exponent={-np.log2(ev[0]) / np.log2(k):.3f}", flush=True)
    # IN-FID ratio R(a) = ||a||_1^2 / a^* G a at a = near-null eigenvector
    a = V[:, 0]
    R = np.abs(a).sum() ** 2 / np.real(a.conj() @ G @ a)
    u = np.exp(1j * np.angle(a))
    fid = 1 / np.real(u.conj() @ np.linalg.solve(G, u))
    print(f"R(a)={R:.6g} log R/log k={np.log(R) / np.log(k):.3f}; "
          f"fidelity of Phi G^-1 u = {fid:.4g} (IN-FID exponent {np.log(1 / fid) / np.log(k):.3f})", flush=True)
    U, _, _ = np.linalg.svd(A.T, full_matrices=False)
    tables = {r: phase_table(r) for r in range(n + 1)}
    inside, margin = closedness(U, n, tables)
    print(f"stabilizer states in span: {inside} (list {k}); closed={inside == k}; margin={margin:.4g}", flush=True)
    if inside > k:
        Sv = in_span_states(U, n, tables)
        best_basis(Sv, k)


def in_span_states(Q, n, tables):
    """All stabilizer states within 1e-6 of span(Q), as rows (streamed)."""
    IPOW = np.array([1, 1j, -1, -1j])
    out = []
    from nested import stream_supports
    for r, idx in stream_supports(n):
        E = tables[r]
        M = Q[idx, :].conj()
        for s in range(0, len(E), 1 << 15):
            P = IPOW[E[s:s + (1 << 15)]] * 2.0 ** (-r / 2)
            proj = np.sum(np.abs(P @ M) ** 2, 1)
            for t in np.flatnonzero(proj > 1 - 1e-10):
                v = np.zeros(2 ** n, dtype=complex)
                v[idx] = P[t]
                out.append(v)
    return np.array(out)


def best_basis(Sv, k):
    """Greedy max-determinant and greedy max-lambda in-span bases (S45380)."""
    for name, crit in (("max-det", "det"), ("max-lambda", "lam")):
        chosen = []
        for _ in range(k):
            best, bv = None, -np.inf
            for c in range(len(Sv)):
                if c in chosen:
                    continue
                B = Sv[chosen + [c]]
                ev = np.linalg.eigvalsh(B.conj() @ B.T)
                val = np.sum(np.log(np.maximum(ev, 1e-300))) if crit == "det" else ev[0]
                if val > bv:
                    best, bv = c, val
            chosen.append(best)
        B = Sv[chosen]
        lam = np.linalg.eigvalsh(B.conj() @ B.T)[0]
        print(f"{name} in-span basis of {len(Sv)} states: lambda_min={lam:.4g} "
              f"log2(1/lam)={-np.log2(lam):.3f} exponent={-np.log2(lam) / np.log2(k):.3f}", flush=True)


if __name__ == "__main__":
    main()
