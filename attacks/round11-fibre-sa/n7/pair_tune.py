"""Schedule tuning for the folded SA on the 8-qubit control (k=6, target T^7) or any (n_orig, fold, k).
usage: pair_tune.py n_orig fold k n_seeds chains tag CONFIG   where CONFIG is a json dict of run_sa_pauli_expansion kwargs"""
import sys, time, json, numpy as np
from stabrank.stabrank_core import run_sa_pauli_expansion
n_orig, fold, k, n_seeds, chains, tag = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
cfg = json.loads(sys.argv[7])
base = dict(initial_temperature=0.3, cooling_rate=0.995, num_iterations_at_temp=1500, min_temperature=1e-4,
            random_replace_prob=0.03, two_func_perturb_prob=0.15, clifford_ratio=0.4, early_exit_threshold=1e-10)
base.update(cfg)
w = np.exp(1j * np.pi / 4)
def Tn(n): return np.array([w ** bin(x).count('1') for x in range(2 ** n)]) / np.sqrt(2 ** n)
target = Tn(n_orig - fold)
print(f"[{tag}] ({n_orig},{fold},{k}) chains {chains} cfg {json.dumps(cfg)}", flush=True)
hits = 0; errs = []
for seed in range(n_seeds):
    t0 = time.time()
    _, basis, _, err, _, _ = run_sa_pauli_expansion(target=target, n_orig=n_orig, p_prime=2, k_subset_size=k, initial_basis=[],
        seed=7000 + 100 * k + seed, num_chains=chains, fold_qubits=fold, **base)
    errs.append(err); hits += err < 1e-8
    print(f"[{tag}] seed {seed}: err {err:.3e} ({time.time()-t0:.0f}s)", flush=True)
    if err < 1e-8: np.save(f"TUNEHIT_{tag}.npy", np.array(basis))
print(f"[{tag}] done: {hits}/{n_seeds} hits; min err {min(errs):.3e}; median {np.median(errs):.3e}", flush=True)
