"""Largest stabilizer extent of rank-2 vectors |0^d> + b |+^d>, d <= 4.

Every pair of d-qubit stabilizer states with overlap 2^(-d/2) is Clifford-equivalent
to (|0^d>, |+^d>) up to phases, and a pair with overlap 2^(-j/2) is such a pair
tensored with a common stabilizer state, so this family covers all rank-2 vectors
on at most d qubits up to Clifford maps and scaling.
Extent: xi(v) = min ||c||_1^2 over v = sum c_phi phi (complex SOCP, cvxpy).
Usage: run_capped.py ... rank2_extent.py [dmax]
"""
import sys
import itertools
import numpy as np
import cvxpy as cp


def stabilizer_states(n):
    """All n-qubit stabilizer states (up to phase) by BFS over H, S, CNOT."""
    dim = 2 ** n
    start = np.zeros(dim, complex)
    start[0] = 1.0
    gates = []
    h = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    s = np.diag([1, 1j])
    for q in range(n):
        for g in (h, s):
            ops = [np.eye(2)] * n
            ops[q] = g
            m = ops[0]
            for o in ops[1:]:
                m = np.kron(m, o)
            gates.append(m)
    for a, b in itertools.permutations(range(n), 2):
        m = np.zeros((dim, dim))
        for x in range(dim):
            bits = [(x >> (n - 1 - i)) & 1 for i in range(n)]
            if bits[a]:
                bits[b] ^= 1
            y = sum(bit << (n - 1 - i) for i, bit in enumerate(bits))
            m[y, x] = 1
        gates.append(m)

    def key(v):
        i = np.argmax(np.abs(v) > 1e-9)
        w = v * np.conj(v[i]) / abs(v[i])
        return tuple(np.round(w, 6).view(float))

    seen = {key(start): start}
    frontier = [start]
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


def extent(v, A):
    c = cp.Variable(A.shape[0], complex=True)
    prob = cp.Problem(cp.Minimize(cp.norm1(c)), [A.T @ c == v])
    prob.solve()
    return prob.value ** 2


def main():
    dmax = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    for d in range(1, dmax + 1):
        A = stabilizer_states(d)
        print(f"d={d}: {A.shape[0]} stabilizer states", flush=True)
        zero = np.zeros(2 ** d, complex)
        zero[0] = 1
        plus = np.ones(2 ** d, complex) / 2 ** (d / 2)
        best = (0, None)
        for r in np.linspace(0.05, 3.0, 60):
            for th in np.linspace(0, np.pi, 25):
                v = zero + r * np.exp(1j * th) * plus
                v = v / np.linalg.norm(v)
                x = extent(v, A)
                if x > best[0]:
                    best = (x, (r, th))
        print(f"d={d}: max xi = {best[0]:.6f} at r={best[1][0]:.3f}, "
              f"theta/pi={best[1][1] / np.pi:.3f}", flush=True)
    print("done", flush=True)


if __name__ == "__main__":
    main()
