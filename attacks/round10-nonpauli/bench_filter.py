import time, numpy as np, os
from stabrank.stabrank_core import run_sa_pauli_expansion, sample_allowed_stabilizer_state
from stabrank import pauli_filter as pf
T=np.array([1,np.exp(1j*np.pi/4)])/np.sqrt(2); tgt=T
for _ in range(4): tgt=np.kron(tgt,T)
tbl=np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tables','forbidden_T5_rank5.npy'))
t0=time.time(); [sample_allowed_stabilizer_state(5,2,tbl,seed=s) for s in range(200)]; print(f"sampler: {(time.time()-t0)/200*1e3:.2f} ms per allowed 5-qubit state")
for name,t in [("unfiltered",None),("filtered",tbl)]:
    t0=time.time()
    r=run_sa_pauli_expansion(target=tgt,n_orig=5,p_prime=2,k_subset_size=5,initial_basis=[],initial_temperature=0.3,cooling_rate=0.97,
        num_iterations_at_temp=500,min_temperature=1e-3,random_replace_prob=0.03,two_func_perturb_prob=0.15,clifford_ratio=0.4,seed=5,num_chains=1,forbidden_paulis=t)
    print(f"{name}: {time.time()-t0:.1f}s for ~{int(np.log(1e-3/0.3)/np.log(0.97))*500} moves, best error {r[3]:.3e}")
