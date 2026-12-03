"""Check a product list against ALL stabilizer states in its span.

Usage: check_closed.py n i1 i2 ... (indices of product states as in
inspan_search.products). Prints the words, the list's lambda_min and its
eigenvector, the number of stabilizer states (entangled included) in the span,
and the greedy in-span basis over all of them.
"""
import sys
import numpy as np
from inspan_search import products, lmin, greedy

LET = "01+-ab"  # a = |+i>, b = |-i>


def word(i, n):
    s = ""
    for _ in range(n):
        s = LET[i % 6] + s
        i //= 6
    return s


def stabilizer_states(n):
    d = 2 ** n
    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    Sg = np.diag([1, 1j])

    def one(g, q):
        m = np.eye(1)
        for t in range(n):
            m = np.kron(m, g if t == q else np.eye(2))
        return m
    gates = [one(H, q) for q in range(n)] + [one(Sg, q) for q in range(n)]
    for a in range(n):
        for b in range(n):
            if a != b:
                P = np.zeros((d, d))
                for x in range(d):
                    y = x ^ ((1 << (n - 1 - b)) if (x >> (n - 1 - a)) & 1 else 0)
                    P[y, x] = 1
                gates.append(P)

    def key(v):
        i = np.flatnonzero(np.abs(v) > 1e-9)[0]
        w = v * np.conj(v[i]) / abs(v[i])
        return tuple(np.round(w.real, 6)) + tuple(np.round(w.imag, 6))
    v0 = np.zeros(d, complex)
    v0[0] = 1
    seen = {key(v0): v0}
    frontier = [v0]
    while frontier:
        new = []
        for v in frontier:
            for g in gates:
                w = g @ v
                k = key(w)
                if k not in seen:
                    seen[k] = w
                    new.append(w)
        frontier = new
    return np.array(list(seen.values()))


def main():
    n = int(sys.argv[1])
    idx = [int(a) for a in sys.argv[2:]]
    P = products(n)
    A = P[idx]
    print("words:", [word(i, n) for i in idx])
    G = A.conj() @ A.T
    w, V = np.linalg.eigh(G)
    print(f"list lambda_min={w[0]:.6f} log2={-np.log2(w[0]):.3f}")
    print("eigvec |c|:", np.round(np.abs(V[:, 0]), 3))
    St = stabilizer_states(n)
    U, sv, _ = np.linalg.svd(A.T, full_matrices=False)
    Q = U[:, :len(idx)]
    res = np.linalg.norm(St.T - Q @ (Q.conj().T @ St.T), axis=0)
    cand = list(np.nonzero(res < 1e-8)[0])
    print(f"stabilizer states in span: {len(cand)} (of {len(St)})")
    ch, l = greedy(St, cand, len(idx))
    print(f"greedy in-span basis over all stabilizer states: log2={-np.log2(max(l, w[0])):.3f}")


if __name__ == "__main__":
    main()
