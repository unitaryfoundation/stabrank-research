import sys, time, numpy as np
from stabrank.stabrank_core import run_sa_pauli_expansion
from stabrank import pauli_filter as pf
n,k=5,5
T=np.array([1,np.exp(1j*np.pi/4)])/np.sqrt(2)
target=T
for _ in range(n-1): target=np.kron(target,T)
tbl=np.load(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'tables','forbidden_T5_rank5.npy')) if sys.argv[1]=='filtered' else None
print(f"mode={sys.argv[1]} forbidden={0 if tbl is None else int(tbl.sum())}",flush=True)
best=1.0
for seed in range(int(sys.argv[2])):
    t0=time.time()
    kk,basis,coeffs,err,cost,_=run_sa_pauli_expansion(target=target,n_orig=n,p_prime=2,k_subset_size=k,initial_basis=[],
        initial_temperature=0.3,cooling_rate=0.995,num_iterations_at_temp=1500,min_temperature=1e-4,
        random_replace_prob=0.03,two_func_perturb_prob=0.15,clifford_ratio=0.4,early_exit_threshold=1e-10,
        seed=1000+seed,num_chains=4,forbidden_paulis=tbl)
    best=min(best,err); print(f"seed {seed}: best_error={err:.3e}  ({time.time()-t0:.0f}s)  running best {best:.3e}",flush=True)
    if err<1e-8:
        np.save(f'sa_t5_{sys.argv[1]}_solution.npy',np.array(basis)); print("FOUND rank-5 decomposition of T^5",flush=True); break
