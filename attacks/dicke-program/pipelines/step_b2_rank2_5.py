"""Five qubits: complete rank-2 pair lists for W_5 and D(5, 2) over all
2423520 stabilizer states, structure and exact check for D(5, 2), and the
symmetry orbit representatives of the dictionary under Sym(W_5) for the
rank-3 enumeration that follows."""
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402

OUT = os.path.join(dl.HERE, "data")
t0 = time.time()
D = dl.load_dictionary(5)
print(f"loaded {D.shape[1]} states, {time.time() - t0:.0f}s", flush=True)

for k in (1, 2):
    psi = dl.dicke(5, k)
    label = f"D(5,{k})"
    ov = np.abs(psi.conj() @ D)
    print(f"{label}: largest overlap with a stabilizer state {ov.max():.6f}", flush=True)
    decs, _ = dl.all_decompositions_psi(psi, D, 2, [], label=label)
    if decs:
        stats = {"real": 0, "css": 0, "term_symmetric": 0, "set_symmetric": 0}
        supports = {}
        vecs = []
        for cols in decs:
            terms = [D[:, c] for c in cols]
            vecs.append(np.column_stack(terms))
            info = dl.describe_decomposition(terms, psi, 5)
            for key in stats:
                stats[key] += int(info[key])
            s = tuple(sorted(info["supports"]))
            supports[s] = supports.get(s, 0) + 1
        print(f"{label}: chi = 2; {len(decs)} pairs; all-real {stats['real']}, all-CSS "
              f"{stats['css']}, every term symmetric {stats['term_symmetric']}, term set "
              f"permutation-invariant {stats['set_symmetric']}; supports {supports}", flush=True)
        terms_param = [dl.term_from_vector(D[:, c], 2, 5) for c in decs[0]]
        coeffs = dl.exact_verify(terms_param, 5, k)
        print(f"{label}: exact check of {decs[0]}: {coeffs}")
        for t, c in zip(terms_param, coeffs):
            print(f"    {c} * {json.dumps(t)}")
        np.savez_compressed(os.path.join(OUT, f"decs_D5_{k}_rank2.npz"), *vecs)
    else:
        print(f"{label}: no rank-2 decomposition; chi >= 3", flush=True)

# orbit representatives for the W_5 rank-3 enumeration
t = time.time()
psi = dl.dicke(5, 1)
gens = dl.dicke_generators(5, 1)
reps, info = dl.orbit_reps(psi, D, gens, antiunitary=True)
print(f"W_5: {len(reps)} pivot orbits under Sym(W_5) with conjugation, {time.time() - t:.0f}s")
np.savez_compressed(os.path.join(OUT, "reps_W5.npz"), reps=reps, roots=info["roots"])
print(f"total {time.time() - t0:.0f}s")
