"""Annealing search for ill-conditioned linearly independent stabilizer lists.

For n qubits and list size k, minimise lambda_min of the Gram matrix over
linearly independent lists of k distinct stabilizer rays. Prints, per (n, k),
the best lambda found and log2(1/lambda), next to the S44580 bound 2^k - 1.
Usage: floor_search.py N KMAX RESTARTS STEPS SEED
"""
import sys
import numpy as np

def stabilizer_states(n):
    d = 2 ** n
    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    S = np.diag([1, 1j])
    def one(g, q):
        ops = [np.eye(2)] * n
        ops[q] = g
        m = ops[0]
        for o in ops[1:]:
            m = np.kron(m, o)
        return m
    gates = [one(H, q) for q in range(n)] + [one(S, q) for q in range(n)]
    for a in range(n):
        for b in range(n):
            if a != b:
                P = np.zeros((d, d))
                for x in range(d):
                    bits = [(x >> (n - 1 - t)) & 1 for t in range(n)]
                    if bits[a]:
                        bits[b] ^= 1
                    y = sum(bit << (n - 1 - t) for t, bit in enumerate(bits))
                    P[y, x] = 1
                gates.append(P)
    def key(v):
        i = np.flatnonzero(np.abs(v) > 1e-9)[0]
        w = v * np.conj(v[i]) / abs(v[i])
        return tuple(np.round(w.real, 6)) + tuple(np.round(w.imag, 6))
    v0 = np.zeros(d, complex); v0[0] = 1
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

def lam(states, idx):
    A = states[idx]
    return np.linalg.eigvalsh(np.conj(A) @ A.T)[0]

def main():
    n, kmax, restarts, steps, seed = map(int, sys.argv[1:6])
    rng = np.random.default_rng(seed)
    st = stabilizer_states(n)
    print(f"n={n} stabilizer states: {len(st)} (array {st.nbytes/2**20:.1f} MiB)", flush=True)
    for k in range(2, kmax + 1):
        best, bidx = 1.0, None
        for r in range(restarts):
            while True:
                idx = rng.choice(len(st), k, replace=False)
                cur = lam(st, idx)
                if cur > 1e-10:
                    break
            for t in range(steps):
                T = 0.5 * (1 - t / steps) + 1e-3
                j = rng.integers(k)
                new = idx.copy(); new[j] = rng.integers(len(st))
                if len(set(new)) < k:
                    continue
                l = lam(st, new)
                if l <= 1e-10:
                    continue
                if np.log2(cur / l) > 0 or rng.random() < 2 ** (np.log2(l / cur) / T):
                    idx, cur = new, l
                if cur < best:
                    best, bidx = cur, idx.copy()
        print(f"n={n} k={k} best_lambda={best:.6e} log2(1/lambda)={np.log2(1/best):.3f} "
              f"S44580_bound_log2={np.log2(2**k-1):.3f} witness={sorted(bidx.tolist())}", flush=True)

if __name__ == "__main__":
    main()
