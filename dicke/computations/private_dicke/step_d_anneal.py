"""Annealed upper bounds for a Dicke state, with exact refit of any hit.

    step_d_anneal.py n k rank [--seeds S] [--seed0 S0] [--chains C] [--iters I]
                     [--cooling R] [--real] [--budget SECONDS]

Same annealer and settings style as autoresearch/run.py, but the target is
D(n, k) and every run is logged to research/private_dicke/data/anneal_log.jsonl
(never to autoresearch/). A hit is converted term by term with
to_witness.term_from_vector and refit exactly against D(n, k); the exact
terms and coefficients are saved under data/.
"""
import argparse
import datetime
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402

OUT = os.path.join(dl.HERE, "data")
LOG = os.path.join(OUT, "anneal_log.jsonl")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("n", type=int)
    ap.add_argument("k", type=int)
    ap.add_argument("rank", type=int)
    ap.add_argument("--seeds", type=int, default=3)
    ap.add_argument("--seed0", type=int, default=1)
    ap.add_argument("--chains", type=int, default=4)
    ap.add_argument("--iters", type=int, default=2000)
    ap.add_argument("--cooling", type=float, default=0.99)
    ap.add_argument("--real", action="store_true")
    ap.add_argument("--budget", type=float, default=480.0)
    a = ap.parse_args()
    from stabrank import generate_random_stabilizer_state
    from stabrank.stabrank_core import run_sa_pauli_expansion
    psi = dl.dicke(a.n, a.k)
    t_start = time.time()
    for seed in range(a.seed0, a.seed0 + a.seeds):
        if time.time() - t_start > a.budget:
            print("budget exhausted", flush=True)
            break
        np.random.seed(seed)
        basis = [generate_random_stabilizer_state(a.n, p=2) for _ in range(a.rank)]
        t0, c0 = time.time(), time.process_time()
        _, funcs, _, err, _, _ = run_sa_pauli_expansion(
            target=psi, n_orig=a.n, p_prime=2, k_subset_size=a.rank, initial_basis=basis,
            initial_temperature=1.0, cooling_rate=a.cooling, num_iterations_at_temp=a.iters,
            min_temperature=1 / 4000, atol=1e-7, two_func_perturb_prob=0.3,
            random_replace_prob=0.05, use_real_qubit_moves=a.real, clifford_ratio=0.5,
            early_exit_threshold=1e-9, seed=seed, num_chains=a.chains)
        secs, cpu = time.time() - t0, time.process_time() - c0
        vecs = [np.asarray(f, dtype=complex) for f in funcs]
        rec = {"when": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
               "target": f"D({a.n},{a.k})", "rank": a.rank, "seed": seed, "chains": a.chains,
               "iters": a.iters, "cooling": a.cooling, "real_moves": a.real,
               "wall_s": round(secs, 1), "cpu_s": round(cpu, 1), "residual": float(err),
               "solved": bool(err < 1e-9)}
        exact = None
        if err < 1e-9:
            try:
                params = [dl.term_from_vector(v, 2, a.n) for v in vecs]
                coeffs = dl.exact_verify(params, a.n, a.k)
                exact = coeffs is not None
                if exact:
                    path = os.path.join(OUT, f"anneal_D{a.n}_{a.k}_rank{a.rank}_seed{seed}.json")
                    with open(path, "w") as f:
                        json.dump({"terms": params, "coeffs": [str(c) for c in coeffs]}, f, indent=1)
                    info = dl.describe_decomposition(vecs, psi, a.n)
                    rec["structure"] = {s: bool(info[s]) for s in
                                        ("real", "css", "term_symmetric", "set_symmetric")}
                    rec["supports"] = info["supports"]
            except dl.NotStabilizer as exc:
                exact = False
                rec["refit"] = f"failed: {exc}"
        rec["exact"] = exact
        with open(LOG, "a") as f:
            f.write(json.dumps(rec, sort_keys=True) + "\n")
        print(f"D({a.n},{a.k}) rank {a.rank} seed {seed}: residual {err:.3e} in {secs:.0f}s wall, "
              f"{cpu:.0f}s CPU" + (", exact refit OK" if exact else
                                  (", refit FAILED" if exact is False else "")), flush=True)
        if exact:
            print(json.dumps(rec.get("structure")), rec.get("supports"))
            return 0
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
