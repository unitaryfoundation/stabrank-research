import sys, time, numpy as np
sys.path.insert(0,__file__.rsplit('/',1)[0])
from phi import Phi, T
from stabrank import generate_random_stabilizer_state
from stabrank.stabrank_core import run_sa_pauli_expansion
SP=__file__.rsplit('/',1)[0]
name,n,k,seed=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
iters=int(sys.argv[5]) if len(sys.argv)>5 else 20000
cool=float(sys.argv[6]) if len(sys.argv)>6 else 0.99
tgt={'phi':Phi,'T':T}[name](n); tgt=tgt/np.linalg.norm(tgt)
np.random.seed(seed)
init=[generate_random_stabilizer_state(n,p=3) for _ in range(k)]
t0=time.time()
_,funcs,coef,err,_,_=run_sa_pauli_expansion(target=tgt,n_orig=n,p_prime=3,k_subset_size=k,
    initial_basis=init,initial_temperature=1.0,cooling_rate=cool,num_iterations_at_temp=iters,
    min_temperature=1/4000,atol=1e-7,two_func_perturb_prob=0.3,random_replace_prob=0.05,
    use_real_qubit_moves=False,clifford_ratio=0.5,early_exit_threshold=1e-9,seed=seed,num_chains=8)
print(f'{name}_{n} k={k} seed={seed} err={err:.3e} time={time.time()-t0:.0f}s',flush=True)
if err<1e-9:
    np.savez(f'{SP}/sol_{name}{n}_k{k}_s{seed}.npz',funcs=np.array(funcs),coef=np.array(coef),target=tgt)
