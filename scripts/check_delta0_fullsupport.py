"""Full-support stabilizer sparsity of delta_0 = 1[x=0] on n qubits (route 1 diagnostics).

Full-support stabilizer states (up to global phase) are the quadratic phases
    s(x) = i^{m.x} (-1)^{q(x)},  m in Z_4^n, q = sum_{i<j} q_ij x_i x_j,   count 4^n 2^{C(n,2)}.
Question: least k with delta_0 in the span of k of them (characters alone need 2^n).
WLOG one state is the constant 1 (multiply the identity by conj(s_1)).
Run: uv run --with numpy python -u scripts/check_delta0_fullsupport.py
"""
import itertools, sys
import numpy as np


def phases(n):
    X = np.array(list(itertools.product([0, 1], repeat=n)))
    pairs = list(itertools.combinations(range(n), 2))
    out = []
    for m in itertools.product(range(4), repeat=n):
        base = 1j ** (X @ np.array(m))
        for qb in itertools.product([0, 1], repeat=len(pairs)):
            q = np.zeros(len(X), dtype=int)
            for (i, j), b in zip(pairs, qb):
                if b:
                    q ^= (X[:, i] & X[:, j])
            out.append(base * (-1.0) ** q)
    return np.array(out)


def search(n, k, chunk=400000):
    P = phases(n)
    N, D = P.shape
    d = np.zeros(D, dtype=complex); d[0] = 1
    combos = itertools.combinations(range(1, N), k - 1)
    tested = 0
    while True:
        batch = list(itertools.islice(combos, chunk))
        if not batch:
            break
        idx = np.array(batch)  # (B, k-1)
        A = np.concatenate([np.broadcast_to(P[0], (len(idx), 1, D)), P[idx]], axis=1)  # (B, k, D)
        A = np.transpose(A, (0, 2, 1))  # (B, D, k)
        Ad = np.concatenate([A, np.broadcast_to(d, (len(idx), D))[:, :, None]], axis=2)  # (B, D, k+1)
        r1 = np.linalg.matrix_rank(A, tol=1e-8)
        r2 = np.linalg.matrix_rank(Ad, tol=1e-8)
        hit = np.nonzero(r2 == r1)[0]
        tested += len(idx)
        if len(hit):
            h = hit[0]
            print(f"n={n}, k={k}: FOUND after {tested} subsets; indices (0,)+{tuple(idx[h])}")
            for j in (0,) + tuple(idx[h]):
                print("   ", np.round(P[j], 2))
            sys.stdout.flush()
            return True
    print(f"n={n}, k={k}: none ({tested} subsets)")
    sys.stdout.flush()
    return False


if __name__ == "__main__":
    for k in (2, 3, 4):
        if search(2, k):
            break
    for k in (2, 3, 4):
        if search(3, k):
            break
