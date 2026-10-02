"""First pass on the k=2, m=10 code states: plain C++ SA at ranks 3..8 (cheap upper bounds) and timing of the
heat-bath engine without slicing (p = 0) at rank 5."""
import sys, time, numpy as np
from codestates import code_state, partitions
from stabrank.stabrank_core import run_sa_pauli_expansion, fibre_anneal
m = int(sys.argv[1]) if len(sys.argv) > 1 else 10
for (a, b, c) in partitions(m):
    psi = code_state(a, b, c); n = m - 2; found = None; t0 = time.time()
    for r in range(1, 9):
        if r == 1:
            from fibre_sa import is_stabilizer
            if is_stabilizer(psi): found = 1; break
            continue
        _, basis, _, err, _, _ = run_sa_pauli_expansion(target=psi, n_orig=n, p_prime=2, k_subset_size=r, initial_basis=[],
            initial_temperature=0.3, cooling_rate=0.99, num_iterations_at_temp=800, min_temperature=1e-4, random_replace_prob=0.03,
            two_func_perturb_prob=0.15, clifford_ratio=0.4, early_exit_threshold=1e-10, seed=11, num_chains=8)
        if err < 1e-8: found = r; break
    print(f"(a,b,c)={(a,b,c)}: plain SA finds rank {found}  ({time.time()-t0:.0f}s)", flush=True)
