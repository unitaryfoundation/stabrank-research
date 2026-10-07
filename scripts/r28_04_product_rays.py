"""Referee checks for S0122, S0123, S0124, S0125 (round 28 route 04). Run: uv run --with numpy python scripts/r28_04_product_rays.py"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r28_04_lib import sigma, amax, stab_states

def st(n, pred, phase=lambda x: 1):
    v = np.zeros(1 << n, dtype=complex)
    for x in range(1 << n):
        if pred(x): v[x] = phase(x)
    return v

bit = lambda x, j: (x >> j) & 1
pop = lambda x: bin(x).count("1")
one, delta = (lambda n: st(n, lambda x: True)), (lambda n, a: st(n, lambda x: x == a))

def kron_cols(B1, B2):
    return np.column_stack([np.kron(B1[:, i], B2[:, j]) for i in range(B1.shape[1]) for j in range(B2.shape[1])])

def is_product(w, n1, n2):
    return np.linalg.matrix_rank(w.reshape(1 << n1, 1 << n2), tol=1e-8) == 1

def report(name, B, n, expect_rays=None, expect_amax=None):
    a, r = amax(B, n)
    flag = "" if (expect_rays in (None, r) and expect_amax in (None, a)) else "   <-- MISMATCH"
    print(f"{name}: dim {B.shape[1]}, rays {r} (expected {expect_rays}), a_max {a} (expected {expect_amax}){flag}")

print("total stabilizer states on 2,3 qubits:", sum(1 for _ in stab_states(2)), sum(1 for _ in stab_states(3)))

# S0122: ray counts of 2-dim spans
report("k=0 Pauli pair (d00,d01)", np.column_stack([delta(2, 0), delta(2, 1)]), 2, 6, 0)
report("k=1 nonorth (1_{x1=0}, d00)", np.column_stack([st(2, lambda x: bit(x, 0) == 0), delta(2, 0)]), 2, 6, 0)
report("k=2 nonorth (1, d00) on 2q", np.column_stack([one(2), delta(2, 0)]), 2, 3, 0)
report("k=3 nonorth (1, d000) on 3q", np.column_stack([one(3), delta(3, 0)]), 3, 2, 0)
V1 = np.column_stack([one(2), st(2, lambda x: True, lambda x: (1j ** bit(x, 0)) * (-1) ** bit(x, 1))])
report("S0105 V1 = (1, i^x1 (-1)^x2), orth k=1", V1, 2, 2, 1)
Q = np.column_stack([one(3), st(3, lambda x: True, lambda x: (-1) ** (bit(x, 0) * bit(x, 1) + bit(x, 0) * bit(x, 2) + bit(x, 1) * bit(x, 2)))])
report("(1, (-1)^{x1x2+x1x3+x2x3}) on 3q (S0110 iii, rigid)", Q, 3, 2, 2)
Qp = np.column_stack([one(2), st(2, lambda x: True, lambda x: (-1) ** (bit(x, 0) * bit(x, 1)))])
report("(1, (-1)^{x1x2}) on 2q (level set a flat: extra ray, L_S=L_V)", Qp, 2, 3, 0)

# S0125: V2 on n0=4
odd = lambda x: pop(x) % 2 == 1
e2 = lambda x: (pop(x) * (pop(x) - 1) // 2) % 2
V2 = np.column_stack([st(4, odd), st(4, odd, lambda x: (-1) ** e2(x))])
report("S0125 V2 on 4 qubits", V2, 4, 2, 2)

# S0123/S0124: tensor products on 4 qubits
W = np.column_stack([one(2), delta(2, 0)])  # 3 rays, Pauli-pair-free, non-rigid
for name, B1, B2, n1, n2 in [("W x W (Pauli-pair-free factors)", W, W, 2, 2),
                              ("V1 x V1 (rigid, S0105 m=2)", V1, V1, 2, 2),
                              ("V1 x W", V1, W, 2, 2)]:
    B = kron_cols(B1, B2)
    rays = sigma(B, 4)
    npr = sum(is_product(w, n1, n2) for w in rays)
    a, r = amax(B, 4, rays)
    r1, r2 = len(sigma(B1, n1)), len(sigma(B2, n2))
    a1, a2 = amax(B1, n1)[0], amax(B2, n2)[0]
    print(f"{name}: rays {r} = {r1}*{r2}? {r == r1 * r2}; products {npr}/{r}; a_max {a} = {a1}+{a2}? {a == a1 + a2}")

P = np.column_stack([st(2, lambda x: bit(x, 0) == 0), st(2, lambda x: bit(x, 0) == 1)])  # 6 rays incl. Pauli pair
B = kron_cols(P, P)
rays = sigma(B, 4)
print(f"P x P (both factors with Pauli pairs): rays {len(rays)} vs 6*6=36; products {sum(is_product(w, 2, 2) for w in rays)}")
