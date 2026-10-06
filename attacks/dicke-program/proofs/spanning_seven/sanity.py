import numpy as np
from stab import *
n = 5
sym = symmetric_stabilizer_states(n)
for k, v in sym.items():
    assert is_stabilizer(n, v), k
print("18 symmetric states on 5 qubits are stabilizer states:", len(sym))
M = np.column_stack(list(sym.values()))
print("rank of V_5:", np.linalg.matrix_rank(M))
# five-block identity as C(x)-span test
e1, o1, e2, o2, e3, o3 = sym["even"], sym["odd"], sym["even_tw"], sym["odd_tw"], sym["0^n"], sym["1^n"]
Xp = lambda x: np.array([x, 1])  # X phi_x coefficients (|0>,|1>)
pairs = [(e1, o1, lambda x: (x, 1)), (e2, o2, lambda x: (-x, 1)), (e3, o3, lambda x: (1, -x))]
vecs = [(lambda x, u=u, w=w, L=L: L(x)[0] * u + L(x)[1] * w) for u, w, L in pairs]
print("five-block identity holds over C(x):", cx_rank_test(vecs, lambda x: phi_pow(n, x)))
# generic frame should fail with 2 pairs
print("two pairs only:", cx_rank_test(vecs[:2], lambda x: phi_pow(n, x)))
# Pauli algebra checks
import random
for _ in range(50):
    a, b = random.randrange(4**n), random.randrange(4**n)
    c, ph = pauli_mul(n, a, b)
    assert np.allclose(pauli_matrix(n, a) @ pauli_matrix(n, b), ph * pauli_matrix(n, c))
    v = np.random.randn(32) + 1j * np.random.randn(32)
    assert np.allclose(apply_pauli(n, a, v), pauli_matrix(n, a) @ v)
    assert paulis_commute(n, a, b) == np.allclose(pauli_matrix(n, a) @ pauli_matrix(n, b), pauli_matrix(n, b) @ pauli_matrix(n, a))
print("pauli algebra ok")
