"""Step 1 of chi(code state) >= 6 on 5 qubits: for every signed Pauli (Q, eps) decide whether the projected
4-qubit target A = Pi_{eps Q} psi has rank <= 4 ("cheap for rank 5").  Pass 1: SA certificates of rank <= 4.
usage: lb_step1.py a b c   (writes lb_<abc>_step1.pkl)"""
import sys, os, time, pickle, itertools, numpy as np
from multiprocessing import Pool
os.environ.setdefault('RANK_DATA_DIR', '/private/tmp/claude-501/-Users-farrokhlabib-Documents-github-analytic-rank/a0fdd138-3c5a-4081-8338-86f29236c486/scratchpad')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'round10-nonpauli'))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'round11-fibre-sa'))
from codestates import code_state
a, b, c = map(int, sys.argv[1:4]); psi = code_state(a, b, c); n = a + b + c - 2; assert n == 5
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"lb_{a}{b}{c}_step1.pkl")

def work(nm):
    from rank4lib import clifford_to_Zlast, slices
    from fibre_sa import is_stabilizer
    from stabrank.stabrank_core import run_sa_pauli_expansion
    U, sigma = clifford_to_Zlast(nm); res = {}
    for eps in (1, -1):
        A, B, beta = slices(psi, n, U, eps, sigma); r = None
        if np.linalg.norm(A) < 1e-9: r = 0
        else:
            An = A / np.linalg.norm(A)
            if is_stabilizer(An): r = 1
            else:
                for rr in (2, 3, 4):
                    for seed in (3, 4):
                        _, _, _, err, _, _ = run_sa_pauli_expansion(target=An, n_orig=4, p_prime=2, k_subset_size=rr, initial_basis=[],
                            initial_temperature=0.3, cooling_rate=0.98, num_iterations_at_temp=500, min_temperature=1e-4,
                            random_replace_prob=0.03, two_func_perturb_prob=0.15, clifford_ratio=0.4, early_exit_threshold=1e-10, seed=seed, num_chains=1)
                        if err < 1e-8: r = rr; break
                    if r: break
        res[eps] = r            # None = SA found nothing up to 4
    return nm, res

if __name__ == '__main__':
    names = [''.join(t) for t in itertools.product('IXYZ', repeat=n)][1:]; t0 = time.time()
    with Pool(10) as pool: out = dict(pool.map(work, names, chunksize=8))
    pickle.dump(out, open(OUT, 'wb'))
    import collections
    cnt = collections.Counter(r for v in out.values() for r in v.values())
    print(f"({a},{b},{c}): SA rank certificates over {2*len(names)} signed Paulis: {dict(sorted(cnt.items(), key=lambda x: (x[0] is None, x[0])))}  ({time.time()-t0:.0f}s)")
