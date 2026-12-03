"""Test CODE: is there a stabilizer code with s logical qubits whose every syndrome
projection keeps the projected list linearly independent?

For random independent lists of k stabilizer states on n qubits, search random
isotropic Pauli subgroups Q of dimension n - s (s = 1, 2, ...) and report the
least s found. Usage: code_test.py N KMAX LISTS TRIES SEED
"""
import sys
import itertools
import numpy as np
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from floor_search import stabilizer_states

I2 = np.eye(2); X = np.array([[0, 1], [1, 0]]); Z = np.diag([1, -1]); Y = 1j * X @ Z

def pauli(a, b):
    m = np.array([[1.0]])
    for x, z in zip(a, b):
        p = I2 if (x, z) == (0, 0) else X if (x, z) == (1, 0) else Z if (x, z) == (0, 1) else -1j * X @ Z
        m = np.kron(m, p)
    return m

def random_isotropic(n, dim, rng):
    vecs = []
    for _ in range(2000):
        if len(vecs) == dim:
            return vecs
        v = rng.integers(0, 2, 2 * n)
        if not v.any():
            continue
        if any((v[:n] @ w[n:] + v[n:] @ w[:n]) % 2 for w in vecs):
            continue
        M = np.array(vecs + [v]) % 2
        if np.linalg.matrix_rank(M.astype(float)) < len(vecs) + 1:  # rough over R; recheck over F2 below
            continue
        vecs.append(v)
    return None

def rank_f2(M):
    M = M.copy() % 2; r = 0
    for c in range(M.shape[1]):
        piv = [i for i in range(r, M.shape[0]) if M[i, c]]
        if not piv:
            continue
        M[[r, piv[0]]] = M[[piv[0], r]]
        for i in range(M.shape[0]):
            if i != r and M[i, c]:
                M[i] ^= M[r]
        r += 1
    return r

def good(Q, A, n):
    Ps = [pauli(v[:n], v[n:]) for v in Q]
    for signs in itertools.product([1, -1], repeat=len(Ps)):
        Pi = np.eye(2 ** n, dtype=complex)
        for s, P in zip(signs, Ps):
            Pi = Pi @ (np.eye(2 ** n) + s * P) / 2
        B = Pi @ A.T
        nz = np.linalg.norm(B, axis=0) > 1e-9
        if nz.sum() and np.linalg.matrix_rank(B[:, nz], tol=1e-9) < nz.sum():
            return False
    return True

def main():
    n, kmax, lists, tries, seed = map(int, sys.argv[1:6])
    rng = np.random.default_rng(seed)
    st = stabilizer_states(n)
    for k in range(2, kmax + 1):
        worst = 0
        for _ in range(lists):
            while True:
                A = st[rng.choice(len(st), k, replace=False)]
                if np.linalg.eigvalsh(np.conj(A) @ A.T)[0] > 1e-9:
                    break
            for s in range(0, n + 1):
                found = s == n
                for _ in range(tries if s < n else 0):
                    Q = random_isotropic(n, n - s, rng)
                    if Q is not None and rank_f2(np.array(Q)) == n - s and good(Q, A, n):
                        found = True
                        break
                if found:
                    worst = max(worst, s)
                    break
        print(f"n={n} k={k} lists={lists} max over lists of least s found={worst}", flush=True)

if __name__ == "__main__":
    main()
