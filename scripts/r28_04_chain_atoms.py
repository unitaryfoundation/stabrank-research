"""Referee checks for S0128 (counterexample), S0129 (top pair of the chain), S0130 (exhaustive on F_2^3).
Run: uv run --with numpy python scripts/r28_04_chain_atoms.py"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from r28_04_lib import stab_states, smith_exps, amax

bit = lambda x, j: (x >> j) & 1
def st(n, pred, phase=lambda x: 1):
    return np.array([phase(x) if pred(x) else 0 for x in range(1 << n)], dtype=complex)

def rays_in(B, S):
    """S: (K, N) array of all stabilizer states; returns the rows lying in the column span of B."""
    Q, _ = np.linalg.qr(B)
    res = S - (S @ Q.conj()) @ Q.T
    return S[np.linalg.norm(res, axis=1) < 1e-8]

# --- S0128 counterexample: B = {1, (-1)^x} on one qubit
S1 = np.array(list(stab_states(1)))
B = np.column_stack([st(1, lambda x: True), st(1, lambda x: True, lambda x: (-1) ** x)])
R = rays_in(B, S1)
N = [[1, 1], [1, -1]]
print("S0128 example: rays", len(R), "(formula rho*1_F predicts 3); a_max", amax(B, 1, list(R))[0],
      "; Smith exponents of atom matrix N:", smith_exps([[1, 1], [1, -1]]))

# --- S0129: chain with L=1, codim-2 X_1, on 4 qubits. P1 = Q1 = {x4=0}, X1 = {x1=x2=0, x4=0}, P0 = {x1=x2=0}, H = P0 \ X1.
S4 = np.array(list(stab_states(4)))
P1 = st(4, lambda x: bit(x, 3) == 0)
Q1 = st(4, lambda x: bit(x, 3) == 0, lambda x: (-1) ** (1 + (1 + bit(x, 0)) * (1 + bit(x, 1))))
P0 = st(4, lambda x: bit(x, 0) == 0 and bit(x, 1) == 0)
X1 = st(4, lambda x: bit(x, 0) == 0 and bit(x, 1) == 0 and bit(x, 3) == 0)
H = st(4, lambda x: bit(x, 0) == 0 and bit(x, 1) == 0 and bit(x, 3) == 1)
V = np.column_stack([P0, Q1, P1])
t = (-2 * P0 + P1 + Q1) / (1 + 1j) ** 2  # varpi^e with e = 2L = 2
print("S0129 chain L=1: t == i*1_H:", np.allclose(t, 1j * H), "; 1_{X1} in V:", len(rays_in(V, X1[None, :])) == 1)
for name, pair in [("(P0,Q1)", [P0, Q1]), ("(P0,P1)", [P0, P1]), ("(P1,Q1) top pair", [P1, Q1])]:
    print("  pair", name, "rays:", len(rays_in(np.column_stack(pair), S4)))
print("  full span rays:", len(rays_in(V, S4)), "(S0500 predicts 8); a_max of span:", amax(V, 4, list(rays_in(V, S4)))[0])

# --- S0130 exhaustive on A = F_2^3 (quadratic q with q(0)=0: 64 functions)
S3 = np.array(list(stab_states(3)))
n = 3
pairs = list(itertools.combinations(range(n), 2))
def quad(lin, qq):
    return lambda x: (sum(lin[i] * bit(x, i) for i in range(n)) + sum(qq[k] * bit(x, i) * bit(x, j) for k, (i, j) in enumerate(pairs))) % 2
quads = [quad(l, q) for l in itertools.product(range(2), repeat=n) for q in itertools.product(range(2), repeat=len(pairs))]
vals = [tuple(f(x) for x in range(1 << n)) for f in quads]
one = st(n, lambda x: True)
def ph(v): return np.array([(-1) ** v[x] for x in range(1 << n)], dtype=complex)
def pair_rays(v): return len(rays_in(np.column_stack([one, ph(v)]), S3))
pr = {v: pair_rays(v) for v in set(vals) if any(v) and not all(v)}
bad = 0; tested = 0; case2 = 0
for v2, v3 in itertools.combinations(pr.keys(), 2):
    vsum = tuple((a + b) % 2 for a, b in zip(v2, v3))
    if not any(vsum) or all(vsum): continue  # dependent
    cells = {(v2[x], v3[x]) for x in range(1 << n)}
    Vq = np.column_stack([one, ph(v2), ph(v3)])
    r = len(rays_in(Vq, S3)); tested += 1
    if len(cells) == 4:
        pairwise = pr[v2] == 2 and pr[v3] == 2 and pr[vsum] == 2
        if (r == 3) != pairwise: bad += 1; print("  S0130(1) MISMATCH", v2, v3, r, pr[v2], pr[v3], pr[vsum])
    else:
        case2 += 1
        if len(cells) != 3: bad += 1; print("  S0130(2) cell count", len(cells))
        cellvecs = np.column_stack([st(n, lambda x, c=c: (v2[x], v3[x]) == c) for c in cells])
        if np.linalg.matrix_rank(np.column_stack([Vq, cellvecs])) != 3: bad += 1; print("  S0130(2) span MISMATCH")
print(f"S0130 on F_2^3: {tested} triples tested ({case2} with an empty cell), mismatches: {bad}")
