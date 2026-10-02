"""Exact chi(D(n, k)) for n <= 4 over the full dictionary: W_2, W_3, W_4,
D(4, 2). For each target: the complete pair list at rank 2 (or its
emptiness), the rank-3 pivot search when rank 2 fails, every decomposition
at the minimal rank up to symmetry, structure of those decompositions, and
an exact check of one decomposition per target.
"""
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402

OUT = os.path.join(dl.HERE, "data")


def is_stabilizer_target(psi, D):
    ov = np.abs(psi.conj() @ D)
    return bool((ov > 1 - 1e-9).any())


def run(n, k, D):
    label = f"D({n},{k})"
    psi = dl.dicke(n, k)
    gens = dl.dicke_generators(n, k)
    t0 = time.time()
    if is_stabilizer_target(psi, D):
        print(f"{label}: is a stabilizer state, chi = 1")
        return {"n": n, "k": k, "chi": 1, "decs": 0}
    rank = 2
    decs, _ = dl.all_decompositions_psi(psi, D, 2, gens, label=label)
    if not decs:
        rank = 3
        decs, _ = dl.all_decompositions_psi(psi, D, 3, gens, label=label)
    if not decs:
        rank = 4
        decs, _ = dl.all_decompositions_psi(psi, D, 4, gens, label=label)
    if not decs:
        print(f"{label}: chi >= 5 (rank 4 excluded)")
        return {"n": n, "k": k, "chi_lower": 5}
    # structure
    stats = {"real": 0, "css": 0, "term_symmetric": 0, "set_symmetric": 0}
    supports = {}
    vecs = []
    for cols in decs:
        terms = [D[:, c] for c in cols]
        vecs.append(np.column_stack(terms))
        info = dl.describe_decomposition(terms, psi, n)
        for key in stats:
            stats[key] += int(info[key])
        supports[tuple(sorted(info["supports"]))] = supports.get(tuple(sorted(info["supports"])), 0) + 1
    print(f"{label}: chi = {rank}; {len(decs)} decompositions listed; "
          f"all-real {stats['real']}, all-CSS {stats['css']}, every term symmetric "
          f"{stats['term_symmetric']}, term set permutation-invariant {stats['set_symmetric']}; "
          f"support-size patterns {supports}; {time.time() - t0:.1f}s")
    # exact check of the first decomposition
    terms_param = [dl.term_from_vector(D[:, c], 2, n) for c in decs[0]]
    coeffs = dl.exact_verify(terms_param, n, k)
    print(f"{label}: exact check of decomposition {decs[0]}: coefficients {coeffs}")
    for t, c in zip(terms_param, coeffs):
        print(f"    {c} * term {json.dumps(t)}")
    np.savez_compressed(os.path.join(OUT, f"decs_D{n}_{k}_rank{rank}.npz"),
                        *[v for v in vecs])
    return {"n": n, "k": k, "chi": rank, "decs": len(decs), "stats": stats,
            "supports": {str(a): b for a, b in supports.items()},
            "example": {"cols": list(map(int, decs[0])), "terms": terms_param,
                        "coeffs": [str(c) for c in coeffs]}}


def main():
    results = []
    for n in (2, 3, 4):
        D = dl.load_dictionary(n)
        print(f"{n} qubits: {D.shape[1]} states")
        for k in range(1, n // 2 + 1):
            results.append(run(n, k, D))
    with open(os.path.join(OUT, "step_a_results.json"), "w") as f:
        json.dump(results, f, indent=1, default=str)


if __name__ == "__main__":
    main()
