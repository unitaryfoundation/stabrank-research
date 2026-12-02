"""Numerical check of the code-capture bound cap_C(T^n) <= F^(n-D) = F^r
for stabilizer codes C of rank r (dimension 2^(n-r)): random subgroups of the
stabilizer groups of random stabilizer states, n <= 6. Prints the largest ratio
cap_C / F^r found for each (n, r); the bound says it is at most 1.
Usage: check_code_capture.py trials seed
"""
import sys
import itertools
import numpy as np

trials, seed = int(sys.argv[1]), int(sys.argv[2])
rng = np.random.default_rng(seed)
F = np.cos(np.pi / 8) ** 2
z = np.exp(1j * np.pi / 4)
P1 = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
S = np.diag([1, 1j])

for n in range(1, 7):
    N = 2**n
    T = np.ones(1)
    for _ in range(n):
        T = np.kron(T, np.array([1, z]) / np.sqrt(2))
    paulis = []
    for idx in itertools.product(range(4), repeat=n):
        m = np.array([[1.0]])
        for i in idx:
            m = np.kron(m, P1[i])
        paulis.append(m)
    best = {}
    for _ in range(trials):
        v = np.zeros(N, dtype=complex)
        v[0] = 1
        for _ in range(6 * n):  # random Clifford circuit
            q = rng.integers(n)
            g = [H, S][rng.integers(2)]
            v = np.kron(np.kron(np.eye(2**q), g), np.eye(2 ** (n - q - 1))) @ v
            if n > 1:
                a, b = rng.choice(n, 2, replace=False)
                d = np.array([-1 if (x >> (n - 1 - a)) & 1 and (x >> (n - 1 - b)) & 1 else 1 for x in range(N)])
                v = d * v
        stab = [np.real(np.vdot(v, p @ v)) * p for p in paulis[1:] if abs(abs(np.vdot(v, p @ v)) - 1) < 1e-6]
        r = rng.integers(0, n + 1)
        P = np.eye(N, dtype=complex)
        rank = 0
        for g in rng.permutation(len(stab)):
            Q = P @ (np.eye(N) + stab[g]) / 2
            if np.linalg.matrix_rank(Q, tol=1e-6) < np.linalg.matrix_rank(P, tol=1e-6):
                P, rank = Q, rank + 1
            if rank == r:
                break
        cap = np.real(np.vdot(T, P @ T))
        best[rank] = max(best.get(rank, 0), cap / F**rank)
    print(n, {k: round(best[k], 6) for k in sorted(best)}, flush=True)
print("DONE")
