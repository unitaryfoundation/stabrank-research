"""Anneal W_a (x) W_b at a given rank with the stabrank C++ kernel.
Usage: anneal_ww.py A B RANK [seeds] [chains] [iters]
Writes found decompositions (vectors) to ww_A_B_rR_seedS.npz."""
import sys, time, json, os
import numpy as np
ROOT = "/Users/vincent.russo/Projects/genesis/stabrank"
sys.path.insert(0, ROOT)
from stabrank import generate_random_stabilizer_state
from stabrank.stabrank_core import run_sa_pauli_expansion

def wvec(m):
    v = np.zeros(2**m, dtype=complex)
    for i in range(m):
        v[1 << i] = 1.0
    return v

def target(a, b):
    v = np.kron(wvec(a), wvec(b))
    return v / np.linalg.norm(v)

def main():
    a, b, rank = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    seeds = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    chains = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    iters = int(sys.argv[6]) if len(sys.argv) > 6 else 8000
    n = a + b
    psi = target(a, b)
    out = os.path.dirname(os.path.abspath(__file__))
    best = None
    for seed in range(1, seeds + 1):
        np.random.seed(seed)
        basis = [generate_random_stabilizer_state(n, p=2) for _ in range(rank)]
        t0 = time.time()
        _, funcs, _, err, _, _ = run_sa_pauli_expansion(
            target=psi, n_orig=n, p_prime=2, k_subset_size=rank, initial_basis=basis,
            initial_temperature=1.0, cooling_rate=0.995, num_iterations_at_temp=iters,
            min_temperature=1 / 4000, atol=1e-7, two_func_perturb_prob=0.3,
            random_replace_prob=0.05, use_real_qubit_moves=False, clifford_ratio=0.5,
            early_exit_threshold=1e-9, seed=seed, num_chains=chains)
        secs = time.time() - t0
        print(f"W{a}xW{b} rank {rank} seed {seed}: residual {err:.4e} in {secs:.0f}s", flush=True)
        with open(os.path.join(out, "log.jsonl"), "a") as f:
            f.write(json.dumps({"a": a, "b": b, "rank": rank, "seed": seed, "chains": chains,
                                "iters": iters, "residual": float(err), "secs": round(secs, 1)}) + "\n")
        if err < 1e-9:
            np.savez(os.path.join(out, f"ww_{a}_{b}_r{rank}_seed{seed}.npz"),
                     *[np.asarray(f, dtype=complex) for f in funcs])
            print("FOUND", flush=True)
            return 0
    return 2

if __name__ == "__main__":
    raise SystemExit(main())
