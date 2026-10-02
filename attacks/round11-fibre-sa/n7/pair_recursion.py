"""chi(T^{n+4}) <= 3 chi(T^n) for n >= 1, from QPG's three-term decomposition of cat_6.

Identity:  T^{(n+4)}  ∝  <cat_2|_{(n, s_1)} ( T^{n} ⊗ cat_6 ),   cat_2 = |00> + i|11>,
contracting the last T qubit with the first cat_6 qubit.  With cat_6 = sum_j c_j s_j (three stabilizer
states, QPG eq. (5)) and T^n = sum_k d_k t_k, every <cat_2|(t_k ⊗ s_j) is a stabilizer state, hence the bound.
In the language of the note this is a uniform mixed lift: E_j(v) = <cat_2|(v ⊗ s_j) is stabilizer-preserving
with E_j|0> = a_j, E_j|1> = mu_j P_j a_j (the Z_1-slices of s_j), and T^5 = sum_j c_j (a_j + omega mu_j P_j a_j).

usage: python pair_recursion.py   -> verifies the identities and writes T7_rank9_recursion.npy (shape 1 x 9 x 128)
"""
import numpy as np, itertools
w = np.exp(1j * np.pi / 4)
def bits(x, n): return [(x >> (n - 1 - q)) & 1 for q in range(n)]
def Tn(n): return np.array([w ** sum(bits(x, n)) for x in range(2 ** n)])

# --- QPG eq. (5): cat_6 = 2^{-3/2}(|0^6> - i|1^6>) + 2^{-1/2} e^{3i pi/4} (E_6 + i K_6)
n = 6; D = 64
s1 = np.zeros(D, complex); s1[0] = 1; s1[-1] = -1j
E6 = np.array([1.0 if sum(bits(x, n)) % 2 == 0 else 0.0 for x in range(D)], complex) / 2 ** 2.5
K6 = np.array([(-1) ** sum(b[i] * b[j] for i in range(n) for j in range(i + 1, n)) * E6[x]
               for x, b in ((x, bits(x, n)) for x in range(D))])
cat6 = 2 ** -1.5 * s1 + 2 ** -0.5 * np.exp(3j * np.pi / 4) * (E6 + 1j * K6)
T6 = Tn(6); even = np.array([(-1) ** sum(bits(x, 6)) for x in range(D)])
cat6_true = T6 + even * T6
assert abs(abs(np.vdot(cat6_true, cat6)) - np.linalg.norm(cat6_true) * np.linalg.norm(cat6)) < 1e-12, "cat_6 identity"
terms6 = [s1 / np.linalg.norm(s1), E6 / np.linalg.norm(E6), K6 / np.linalg.norm(K6)]
coef6 = [2 ** -1.5 * np.linalg.norm(s1), 2 ** -0.5 * np.exp(3j * np.pi / 4) * np.linalg.norm(E6),
         2 ** -0.5 * np.exp(3j * np.pi / 4) * 1j * np.linalg.norm(K6)]

# --- the contraction E(v ⊗ s) = <cat_2|_{(v_last, s_1)} (v ⊗ s): drops the last qubit of v and the first of s
def contract(v, s):
    nv = int(np.log2(len(v))); ns = int(np.log2(len(s)))
    v = v.reshape(2 ** (nv - 1), 2); s = s.reshape(2, 2 ** (ns - 1))
    return (np.outer(v[:, 0], s[0]) + (-1j) * np.outer(v[:, 1], s[1])).reshape(-1)   # <00| - i<11|

for m in (1, 2, 3):   # identity T^{m+4} ∝ <cat_2|(T^m ⊗ cat_6)
    lhs = contract(Tn(m), cat6); rhs = Tn(m + 4)
    assert np.linalg.norm(lhs - (np.vdot(rhs, lhs) / np.vdot(rhs, rhs)) * rhs) < 1e-12, f"identity m={m}"
print("identity T^{m+4} ∝ <cat_2|(T^m ⊗ cat_6) verified for m = 1,2,3")

# --- rank-3 decomposition of T^3 by exhaustive search over the 1080 stabilizer states
H = np.array([[1, 1], [1, -1]]) / np.sqrt(2); S = np.diag([1, 1j]); I2 = np.eye(2)
def kron(*ms):
    out = np.array([[1.0 + 0j]])
    for M in ms: out = np.kron(out, M)
    return out
gens = []
for q in range(3):
    ops = [I2] * 3; ops[q] = H; gens.append(kron(*ops)); ops[q] = S; gens.append(kron(*ops))
for a, b in [(0, 1), (1, 2), (0, 2)]:
    M = np.eye(8, dtype=complex)
    for x in range(8):
        bx = bits(x, 3)
        if bx[a] and bx[b]: M[x, x] = -1
    gens.append(M)
def canon(v):
    j = np.argmax(np.abs(v) > 1e-9); v = v / v[j]; return tuple(np.round(v, 6).view(float))
v0 = np.zeros(8, complex); v0[0] = 1; states = {canon(v0): v0}; frontier = [v0]
while frontier:
    nf = []
    for v in frontier:
        for g in gens:
            u = g @ v; k = canon(u)
            if k not in states: states[k] = u; nf.append(u)
    frontier = nf
St = np.array(list(states.values())); assert len(St) == 1080
T3 = Tn(3); T3n = T3 / np.linalg.norm(T3); found = None
for i in range(len(St)):
    for j in range(i + 1, len(St)):
        Q, _ = np.linalg.qr(np.array([St[i], St[j]]).T); rho = T3n - Q @ (Q.conj().T @ T3n)
        P = St - (St @ Q.conj()) @ Q.T; pn = np.linalg.norm(P, axis=1); ip = np.abs(P @ rho.conj())
        k = np.where((pn > 1e-9) & (np.abs(ip - pn * np.linalg.norm(rho)) < 1e-9))[0]
        if len(k): found = (i, j, int(k[0])); break
    if found: break
t3 = [St[i] for i in found]; d3 = np.linalg.lstsq(np.array(t3).T, T3, rcond=None)[0]
assert np.linalg.norm(np.array(t3).T @ d3 - T3) < 1e-12

# --- the nine terms <cat_2|(t_k ⊗ s_j)
terms, coefs = [], []
for c, s in zip(coef6, terms6):
    for dk, tk in zip(d3, t3):
        u = contract(tk, s); nu = np.linalg.norm(u)
        terms.append(u / nu); coefs.append(c * dk * nu)
T7 = Tn(7); A = np.array(terms).T; lam = np.vdot(T7, A @ np.array(coefs)) / np.vdot(T7, T7)
assert np.linalg.norm(A @ np.array(coefs) - lam * T7) < 1e-12
Dn = 128; idx = np.arange(Dn); pc = np.array([bin(i).count('1') for i in range(Dn)])
def pauli(v, x, z): return ((1j ** pc[x & z]) * np.where(pc[z & idx] & 1, -1, 1) * v)[idx ^ x]
for u in terms:
    supp = np.abs(u) > 1e-9; cnt = 0
    for x in range(Dn):
        if not np.array_equal(supp, supp[idx ^ x]): continue
        for z in range(Dn):
            if abs(abs(np.vdot(u, pauli(u, x, z))) - 1) < 1e-9: cnt += 1
    assert cnt == Dn
print("T^7 = sum of 9 stabilizer states <cat_2|(t_k ⊗ s_j): verified (128 stabilizing Paulis per term)")
np.save("T7_rank9_recursion.npy", np.array(terms)[None])
print("written T7_rank9_recursion.npy")
