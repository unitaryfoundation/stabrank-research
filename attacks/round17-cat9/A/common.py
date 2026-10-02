"""Round 17 A: cat targets in the parity picture, star-CNOT slicing, product stage 1."""
import sys, os, itertools, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'round11-fibre-sa'))
from fibre_sa import kron_op, pauli_matrix, H, Z, is_stabilizer, verify, unslice

def cat_full(m):
    """cat_m = sum_{|x| even} i^{|x|/2} |x>, unnormalised, m qubits."""
    v = np.zeros(2 ** m, complex)
    for x in range(2 ** m):
        w = bin(x).count('1')
        if w % 2 == 0: v[x] = 1j ** (w // 2)
    return v

def g(n):
    """parity picture of cat_{n+1}: g_n = sum_y i^{ceil(|y|/2)} |y>, unnormalised."""
    return np.array([1j ** ((bin(y).count('1') + 1) // 2) for y in range(2 ** n)], complex)

def slicing_clifford(name):
    """Clifford U with U Q U^dag = Z_last; star CNOTs (support -> last support qubit), so untouched qubits keep their meaning."""
    n = len(name); U = np.eye(2 ** n, dtype=complex); Sdg = np.diag([1, -1j])
    for q, c in enumerate(name):
        if c == 'X': U = kron_op(H, q, n) @ U
        if c == 'Y': U = kron_op(H @ Sdg, q, n) @ U
    supp = [q for q, c in enumerate(name) if c != 'I']; idx = np.arange(2 ** n)
    bit = lambda y, q: (y >> (n - 1 - q)) & 1
    perm = idx.copy(); last = supp[-1]
    for a in supp[:-1]: perm = perm ^ (bit(perm, a) << (n - 1 - last))
    if last != n - 1:
        d = bit(perm, last) ^ bit(perm, n - 1); perm = perm ^ (d << (n - 1 - last)) ^ d
    Pm = np.zeros((2 ** n, 2 ** n), dtype=complex); Pm[perm, idx] = 1; U = Pm @ U
    assert np.allclose(U @ pauli_matrix(name) @ U.conj().T, kron_op(Z, n - 1, n))
    return U

def slices(psi, name, eps):
    U = slicing_clifford(name); v = (U @ psi).reshape(-1, 2); beta = 0 if eps == 1 else 1
    return v[:, beta].copy(), v[:, 1 - beta].copy(), U, beta

def factorize(A, m):
    """Split A (m qubits) into tensor factors: list of (qubits, vector)."""
    T = A.reshape([2] * m)
    def rec(qs, vec):
        k = len(qs)
        if k == 1: return [(qs, vec)]
        t = vec.reshape([2] * k)
        for size in range(1, k // 2 + 1):
            for S in itertools.combinations(range(k), size):
                if size * 2 == k and 0 not in S: continue
                R = [q for q in range(k) if q not in S]
                M = np.transpose(t, list(S) + R).reshape(2 ** size, -1)
                s = np.linalg.svd(M, compute_uv=False)
                if s[1] < 1e-9 * s[0]:
                    u, sv, vh = np.linalg.svd(M)
                    return rec([qs[i] for i in S], u[:, 0] * sv[0]) + rec([qs[i] for i in R], vh[0])
        return [(qs, vec)]
    return rec(list(range(m)), A)

def assemble(factors, choice, m):
    """tensor product of chosen vectors (one per factor) placed on the factor qubits."""
    order = [q for qs, _ in factors for q in qs]
    v = np.ones(1, complex)
    for c in choice: v = np.kron(v, c)
    t = v.reshape([2] * m)
    return np.transpose(t, np.argsort(order)).reshape(-1)

def sa_decompose(vec, m, p, seed, iters_at_T=600):
    from stabrank.stabrank_core import run_sa_pauli_expansion
    An = vec / np.linalg.norm(vec)
    if p == 1: return [An] if is_stabilizer(An) else None
    _, basis, _, err, _, _ = run_sa_pauli_expansion(target=An, n_orig=m, p_prime=2, k_subset_size=p, initial_basis=[], initial_temperature=0.3,
        cooling_rate=0.99, num_iterations_at_temp=iters_at_T, min_temperature=1e-4, random_replace_prob=0.03, two_func_perturb_prob=0.15,
        clifford_ratio=0.4, early_exit_threshold=1e-10, seed=seed, num_chains=1)
    if err > 1e-8: return None
    ts = [np.array(b) / np.linalg.norm(b) for b in basis]
    return ts if all(is_stabilizer(t) for t in ts) else None

def keyof(ts):
    return tuple(sorted(tuple(np.round(t / t[np.argmax(np.abs(t) > 1e-9)], 4)) for t in ts))
