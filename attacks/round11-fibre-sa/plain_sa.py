"""Baseline: plain C++ SA on T^n at rank r; saves the decompositions found.  usage: plain_sa.py n r n_seeds"""
import sys, time, numpy as np
from fibre_sa import t_state
from stabrank.stabrank_core import run_sa_pauli_expansion
n,r,ns=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
psi=t_state(n); sols=[]; times=[]
for seed in range(ns):
    t0=time.time()
    _,basis,_,err,_,_=run_sa_pauli_expansion(target=psi,n_orig=n,p_prime=2,k_subset_size=r,initial_basis=[],
        initial_temperature=0.3,cooling_rate=0.995,num_iterations_at_temp=1500,min_temperature=1e-4,
        random_replace_prob=0.03,two_func_perturb_prob=0.15,clifford_ratio=0.4,early_exit_threshold=1e-10,seed=500+seed,num_chains=4)
    dt=time.time()-t0; times.append(dt)
    print(f"seed {seed}: err {err:.2e} in {dt:.1f}s",flush=True)
    if err<1e-8: sols.append(np.array(basis))
print(f"T^{n} rank {r}: {len(sols)}/{ns} runs succeeded (4 chains each), mean {np.mean(times):.1f}s/run")
np.save(f"plain_T{n}_r{r}.npy",np.array(sols))
