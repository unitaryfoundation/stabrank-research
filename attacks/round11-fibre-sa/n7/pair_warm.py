"""Warm-start test: control (8,1,6) starting from cat_6 x T^2 with `drop` terms replaced by random states; also (8,1,5) from 5 of the 6 terms.
usage: pair_warm.py k drop n_seeds chains [cooling iters T0]"""
import sys, time, numpy as np
from stabrank.stabrank_core import run_sa_pauli_expansion, sample_allowed_stabilizer_state
k, drop, n_seeds, chains = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
cooling = float(sys.argv[5]) if len(sys.argv) > 5 else 0.995; iters = int(sys.argv[6]) if len(sys.argv) > 6 else 1500; T0 = float(sys.argv[7]) if len(sys.argv) > 7 else 0.1
w = np.exp(1j * np.pi / 4)
def bits(x, n): return [(x >> (n - 1 - q)) & 1 for q in range(n)]
def Tn(n): return np.array([w ** bin(x).count('1') for x in range(2 ** n)]) / np.sqrt(2 ** n)
n = 6; D = 64
s1 = np.zeros(D, complex); s1[0] = 1; s1[-1] = -1j
E6 = np.array([1.0 if sum(bits(x, n)) % 2 == 0 else 0.0 for x in range(D)], complex)
K6 = np.array([(-1) ** sum(b[i] * b[j] for i in range(n) for j in range(i + 1, n)) * E6[x] for x, b in ((x, bits(x, n)) for x in range(D))])
phi0 = np.array([1, 0, 0, 1j], complex); phi1 = np.array([0, 1, 1, 0], complex)
terms = [np.kron(s, p) for s in (s1, E6, K6) for p in (phi0, phi1)]
terms = [t / np.linalg.norm(t) for t in terms]
target = Tn(7)
F = np.array([t[:128] + np.conj(w) * t[128:] for t in terms]); c = np.linalg.lstsq(F.T, target, rcond=None)[0]
print("cat_6 x T^2 folds to T^7:", np.linalg.norm(F.T @ c - target) < 1e-10, flush=True)
rng = np.random.default_rng(0)
def random_stab(seed):
    # random 8-qubit stabilizer state: random Clifford-ish from the engine's generator via a 1-chain 0-iteration run is awkward; use random product of |0>,|+>,|+i> then random CX/CZ/H/S via numpy
    v = np.zeros(256, complex); v[0] = 1
    r = np.random.default_rng(seed)
    idx = np.arange(256)
    def X(v, q): return v[idx ^ (1 << (7 - q))]
    def Z(v, q): return v * np.where((idx >> (7 - q)) & 1, -1, 1)
    def S(v, q): return v * np.where((idx >> (7 - q)) & 1, 1j, 1)
    def H(v, q):
        m = (idx >> (7 - q)) & 1; vf = v[idx ^ (1 << (7 - q))]
        return (np.where(m, -v, v) + vf) / np.sqrt(2) if False else (np.where(m == 0, v + vf, vf - v)) / np.sqrt(2)
    def CZ(v, a, b): return v * np.where(((idx >> (7 - a)) & 1) & ((idx >> (7 - b)) & 1), -1, 1)
    for _ in range(60):
        op = r.integers(5); q = int(r.integers(8)); q2 = int(r.integers(8))
        if op == 0: v = X(v, q)
        elif op == 1: v = Z(v, q)
        elif op == 2: v = S(v, q)
        elif op == 3: v = H(v, q)
        elif q2 != q: v = CZ(v, q, q2)
    return v / np.linalg.norm(v)
hits = 0
for seed in range(n_seeds):
    init = list(terms)
    keep = list(rng.permutation(6))[:k]
    init = [terms[i] for i in keep]
    for d in range(min(drop, k)): init[d] = random_stab(100 * seed + d)
    t0 = time.time()
    _, basis, _, err, _, _ = run_sa_pauli_expansion(target=target, n_orig=8, p_prime=2, k_subset_size=k, initial_basis=init,
        initial_temperature=T0, cooling_rate=cooling, num_iterations_at_temp=iters, min_temperature=1e-4,
        random_replace_prob=0.03, two_func_perturb_prob=0.15, clifford_ratio=0.4, early_exit_threshold=1e-10, seed=500 + seed, num_chains=chains, fold_qubits=1)
    hits += err < 1e-8
    print(f"k={k} drop={drop} seed {seed}: err {err:.3e} ({time.time()-t0:.0f}s)", flush=True)
    if err < 1e-8 and k < 6: np.save(f"WARMHIT_k{k}.npy", np.array(basis)); print("*** HIT", flush=True)
print(f"k={k} drop={drop}: {hits}/{n_seeds} hits", flush=True)
