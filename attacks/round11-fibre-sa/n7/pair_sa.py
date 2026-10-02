"""Pauli-pair ansatz via the folded SA engine.
Search B = sum_{i<=k} c_i s_i with s_i stabilizer states on n_orig qubits such that (<T|^{fold} x I) B ∝ T^{n_orig-fold}.
Each s_i folds to a Pauli pair (fold=1) or a stabilizer-preserving image of T^{fold} (fold>=2); a hit gives
chi(T^{n+b}) <= k chi(T^n) with b = n_orig - 2 fold, exponent log2(k)/b.
usage: pair_sa.py n_orig fold k n_seeds chains tag [cooling] [iters]"""
import sys, time, numpy as np
sys.path.insert(0, '..')
from stabrank.stabrank_core import run_sa_pauli_expansion
n_orig, fold, k, n_seeds, chains, tag = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
cooling = float(sys.argv[7]) if len(sys.argv) > 7 else 0.995
iters = int(sys.argv[8]) if len(sys.argv) > 8 else 1500
w = np.exp(1j * np.pi / 4)
def Tn(n): return np.array([w ** bin(x).count('1') for x in range(2 ** n)]) / np.sqrt(2 ** n)
target = Tn(n_orig - fold); b = n_orig - 2 * fold
print(f"[{tag}] B on {n_orig} qubits, fold {fold}, target T^{n_orig-fold}, k={k}: would give chi(T^(n+{b})) <= {k} chi(T^n), exponent {np.log2(k)/b:.4f}", flush=True)
hits = []
for seed in range(n_seeds):
    t0 = time.time()
    _, basis, _, err, _, _ = run_sa_pauli_expansion(target=target, n_orig=n_orig, p_prime=2, k_subset_size=k, initial_basis=[],
        initial_temperature=0.3, cooling_rate=cooling, num_iterations_at_temp=iters, min_temperature=1e-4,
        random_replace_prob=0.03, two_func_perturb_prob=0.15, clifford_ratio=0.4, early_exit_threshold=1e-10,
        seed=1000 * k + seed, num_chains=chains, fold_qubits=fold)
    print(f"[{tag}] seed {seed}: err {err:.3e} ({time.time()-t0:.0f}s)", flush=True)
    if err < 1e-8:
        hits.append(np.array(basis)); np.save(f"PAIRHITS_{tag}.npy", np.array(hits))
        print(f"[{tag}] *** HIT: B with {k} terms folding to T^{n_orig-fold}; saved PAIRHITS_{tag}.npy", flush=True)
print(f"[{tag}] done: {len(hits)}/{n_seeds} seeds hit", flush=True)
