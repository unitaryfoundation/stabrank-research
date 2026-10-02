"""Pure point of the rank-8 slice lift: best 2-term stabilizer approximation of the other slice B (C++ SA, several seeds)."""
import sys, numpy as np
from common import *
from stabrank.stabrank_core import run_sa_pauli_expansion
psi = g(8); psi = psi / np.linalg.norm(psi)
for name in ['ZZIIIIII', 'ZZZIIIII', 'ZZZZIIII', 'ZIIIIIII', 'XXIIIIII']:
    eps = -1 if name == 'XXIIIIII' else 1
    A, B, U, beta = slices(psi, name, eps); nb = np.linalg.norm(B); errs = []
    for seed in range(6):
        _, basis, _, err, _, _ = run_sa_pauli_expansion(target=B / nb, n_orig=7, p_prime=2, k_subset_size=2, initial_basis=[], initial_temperature=0.3,
            cooling_rate=0.99, num_iterations_at_temp=400, min_temperature=1e-4, random_replace_prob=0.03, two_func_perturb_prob=0.15,
            clifford_ratio=0.4, early_exit_threshold=1e-10, seed=seed, num_chains=1)
        errs.append(err * nb)
    print(f"{'+' if eps == 1 else '-'}{name}: |B|={nb:.4f}, best 2-term approx residual (scaled to |psi|=1): {min(errs):.4f}  all {np.round(sorted(errs), 4)}", flush=True)
