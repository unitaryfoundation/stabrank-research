"""Alternating search for R_free(n, k) with the public C++ annealing kernel.

R_free(n, k) is the least r such that the span of r stabilizer states contains
a vector supported exactly on the weight-k layer with all layer coordinates
nonzero.  The search alternates two steps.  (1) For a weighted layer target
t_w = sum_{|x| = k} w_x |x> the kernel run_sa_pauli_expansion anneals an
r-tuple of stabilizer states toward t_w (fixed target).  (2) For the tuple
returned, the largest eigenvalue sigma^2 of P_L P_V P_L (P_V the projector
onto the span, P_L onto the layer coordinates) and its eigenvector v are
computed; sigma^2 = 1 exactly when the span contains a layer-supported
vector, and v is the layer vector closest to the span.  The weights are
replaced by v (moduli clamped away from zero so that the target keeps full
support), the kernel is warm-started from the tuple, and the two steps
repeat.  Replacing w by v never increases the residual 1 - ||P_V t||^2 for
the current span, so the alternation is a descent.

A numerical hit (1 - sigma^2 < 1e-9) is verified exactly with
free_weights_anneal.exact_intersection: canonical Gaussian-integer terms
through the repository's to_witness.term_from_vector, exact rational
nullspace over Q(i) for the intersection of the span with the layer
subspace, and the list of layer coordinates forced to zero on that
intersection.  A hit with no forced zero is a full-support hit, and an
explicit Gaussian-integer witness is written.

Usage: free_weights_alternate.py N K R SECONDS [SEED] [ITERS] [CHAINS]
Logs: free_weights_alt_runs.jsonl (one line per trial: plateau values) and
free_weights_hits.jsonl (every exactly verified hit).  Numerics prove
nothing; only the exact check does.
"""
import json
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, "/Users/vincent.russo/Projects/genesis/stabrank")
from stabrank.stabrank_core import run_sa_pauli_expansion  # noqa: E402
from free_weights_anneal import Cube, random_stabilizer, exact_intersection, NotStabilizer  # noqa: E402

W_LO = 0.25


def span_top(cube, terms):
    S = np.stack([t / np.linalg.norm(t) for t in terms], axis=1)
    Q, _ = np.linalg.qr(S)
    QL = Q[cube.layer]
    U, s, Vh = np.linalg.svd(QL, full_matrices=False)
    v = QL @ Vh[0].conj()
    return float(s[0] ** 2), v


def clamp(v, rng):
    a = np.abs(v)
    v = v / a.max()
    a = np.abs(v)
    small = a < W_LO
    v = v.copy()
    v[small & (a > 0)] *= W_LO / a[small & (a > 0)]
    v[a == 0] = W_LO * np.exp(1j * rng.uniform(0, 2 * np.pi, int((a == 0).sum())))
    return v


def main():
    n, k, r, seconds = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    iters = int(sys.argv[6]) if len(sys.argv) > 6 else 400
    chains = int(sys.argv[7]) if len(sys.argv) > 7 else 2
    rng = np.random.default_rng(seed)
    np.random.seed(seed)
    cube = Cube(n, k)
    m = len(cube.layer)
    t_end = time.time() + seconds
    runlog = open(os.path.join(HERE, "free_weights_alt_runs.jsonl"), "a")
    hitlog = open(os.path.join(HERE, "free_weights_hits.jsonl"), "a")

    def target(w):
        t = np.zeros(cube.N, dtype=complex)
        t[cube.layer] = w
        return t / np.linalg.norm(t)

    trial = 0
    full_hits = 0
    seen = set()
    while time.time() < t_end and not full_hits:
        trial += 1
        t0 = time.time()
        mode = rng.integers(0, 3)
        if mode == 0:
            w = np.ones(m, dtype=complex)
        elif mode == 1:
            w = clamp(np.exp(1j * rng.uniform(0, 2 * np.pi, m)) * rng.uniform(W_LO, 1, m), rng)
        else:
            w = (1j ** rng.integers(0, 4, m)) * rng.choice([0.5, 1.0, 2.0], m)
            w = clamp(w, rng)
        basis = [random_stabilizer(cube, rng) for _ in range(r)]
        best_gap, best_err = 1.0, 1.0
        partial = 0
        rounds = 0
        stall = 0
        while time.time() < t_end and rounds < 12:
            rounds += 1
            out = run_sa_pauli_expansion(
                target=target(w), n_orig=n, p_prime=2, k_subset_size=r, initial_basis=basis,
                initial_temperature=0.3 if rounds > 1 else 1.0, cooling_rate=0.995,
                num_iterations_at_temp=iters, min_temperature=1 / 4000, atol=1e-7,
                two_func_perturb_prob=0.3, random_replace_prob=0.05, use_real_qubit_moves=False,
                clifford_ratio=0.5, early_exit_threshold=1e-10, seed=int(rng.integers(1, 1 << 30)),
                num_chains=chains)
            funcs, err = [np.asarray(f, dtype=complex) for f in out[1]], float(out[3])
            sig, v = span_top(cube, funcs)
            gap = 1.0 - sig
            if gap < best_gap - 1e-12:
                best_gap, stall = gap, 0
            else:
                stall += 1
            best_err = min(best_err, err)
            if gap < 1e-9:
                key = tuple(sorted(tuple(np.round(np.abs(f) / np.abs(f).max(), 5)) for f in funcs))
                if key not in seen:
                    seen.add(key)
                    try:
                        canon, dim, forced, witness = exact_intersection(cube, funcs)
                    except NotStabilizer as exc:
                        canon, dim, forced, witness = None, None, ["not-stabilizer: " + str(exc)], None
                    rec = dict(method="alternate", n=n, k=k, r=r, seed=seed, trial=trial, round=rounds,
                               residual=err, one_minus_sigma=gap, intersection_dim=dim,
                               forced_zero_layer_coords=len(forced) if dim is not None else forced,
                               full_support=bool(dim and not forced),
                               dims=[c["k"] for c in canon] if canon else None,
                               terms=canon, witness=witness)
                    hitlog.write(json.dumps(rec) + "\n")
                    hitlog.flush()
                    if rec["full_support"]:
                        full_hits += 1
                        print(f"FULL-SUPPORT HIT n={n} k={k} r={r} trial={trial} round={rounds} "
                              f"dims={rec['dims']} dim K={dim}", flush=True)
                        break
                    partial += 1
                # partial layer vector: push the weights away from it
                w = clamp(v + 0.5 * np.exp(1j * rng.uniform(0, 2 * np.pi, m)) * rng.uniform(0, 1, m), rng)
                basis = funcs
                if stall >= 4:
                    break
                continue
            if stall >= 4:
                break
            w = clamp(v, rng)
            basis = funcs
        runlog.write(json.dumps(dict(n=n, k=k, r=r, seed=seed, trial=trial, mode=int(mode), rounds=rounds,
                                     secs=round(time.time() - t0, 1), best_one_minus_sigma=best_gap,
                                     best_residual=best_err, partial_hits=partial)) + "\n")
        runlog.flush()
    print(f"done n={n} k={k} r={r} seed={seed}: trials={trial} full_hits={full_hits}", flush=True)


if __name__ == "__main__":
    main()
