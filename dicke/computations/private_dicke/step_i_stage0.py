"""Stage 0 of the rank-4 exclusions: one sliced qubit, three visible terms
and one hidden term.

    python step_i_stage0.py D72 [--bases a b] [--max-present p]
    python step_i_stage0.py W7  [--bases a b] [--max-present p]

D(7,2) = |0> D(6,2) + |1> W_6 and W_7 = |0> W_6 + |1> |0^6>. A rank-4
decomposition whose slice x_q = 0 sees exactly three terms has those three
forming a minimal decomposition of the slice-0 target (chi = 3 for D(6,2)
and for W_6), one per orbit of the admissible group, and the fourth term
lives on slice 1 only, where it equals the residual
    other - sum_i d_i mu_i Q_i u_i   (mu_i in {0, 1, i, -1, -i}),
which must be a stabilizer state. Every decomposition with a term whose
support has some coordinate fixed to 1 is of this kind (with respect to
that qubit), so after this stage every fixed coordinate of every term is 0.

On six qubits each base term has 4 2^6 + 1 = 257 options on the other
slice, 257^3 = 16,974,593 residuals per base. The search is split by the
set of base terms present on the other slice (|present| = 0, 1, 2 cost
1 + 3 256 + 3 256^2 residuals, |present| = 3 costs 256^3); --max-present
caps the pattern size and --bases a b runs the representatives a..b-1.

For W_7 the search returns genuine rank-4 decompositions (chi(W_7) = 4):
they are the rank-4 decompositions of W_7 with some slice x_q = 0 seeing
exactly three terms, and their count is reported. For D(7,2) a hit would be
a rank-4 decomposition and would settle chi(D(7,2)) = 4.
"""
import itertools
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402
import dicke_cover as dc  # noqa: E402

which = sys.argv[1] if len(sys.argv) > 1 else "D72"
max_present = int(sys.argv[sys.argv.index("--max-present") + 1]) if "--max-present" in sys.argv else 3
if "--bases" in sys.argv:
    j = sys.argv.index("--bases")
    base_range = (int(sys.argv[j + 1]), int(sys.argv[j + 2]))
else:
    base_range = None
t0 = time.time()
if which == "D72":
    geom = dc.Geometry(7, 2, 1)
    base_file = "decs_D6_2_rank3_lifted.npz"
    base_gens = dl.dicke_generators(6, 2)
    names = ["swap01", "cycle", "S^n", "K_n", "conj"]
else:
    geom = dc.Geometry(7, 1, 1)
    base_file = "decs_D6_1_rank3_lifted.npz"
    base_gens = dl.dicke_generators(6, 1)
    names = ["swap01", "cycle", "S^n", "K_n", "CZ_01", "conj"]

print(f"{geom.label()} along qubit 0: slice 0 = {geom.slice_label(0)}, slice 1 = {geom.slice_label(1)}")
print("admissibility of the base group generators (all must pass, else the representatives are too few):")
assert len(names) == len(base_gens)
for (g, anti), name in zip(base_gens, names):
    corr = dc.admissible(g, anti, geom)
    print(f"  {name:7s}: {'admissible, l=%s q=%s' % (corr[0], corr[1]) if corr else 'REJECTED'}")
    assert corr is not None

z = np.load(os.path.join(dl.HERE, "data", base_file))
decs = [z[k] for k in z.files]
lo, hi = base_range if base_range else (0, len(decs))
print(f"{len(decs)} base decompositions of {geom.slice_label(0)} (one per orbit); running {lo}..{hi - 1}, "
      f"presence patterns of size <= {max_present}")
a, b = geom.table[0].astype(complex), geom.table[1].astype(complex)
target = geom.full
seen = {}
per_pattern = {}
n_res = n_pre = n_zero = 0
for j in range(lo, hi):
    M = decs[j]
    terms = [M[:, i] for i in range(M.shape[1])]
    tj = time.time()
    line = []
    for size in range(0, min(3, max_present) + 1):
        for present in itertools.combinations(range(3), size):
            found, nr, npre, nz = dc.hidden_lift(terms, a, b, 6, 0, target, present=set(present))
            n_res += nr
            n_pre += npre
            n_zero += nz
            new = 0
            for t in found:
                if dc.dec_key(t) not in seen:
                    seen[dc.dec_key(t)] = t
                    new += 1
            per_pattern[size] = per_pattern.get(size, 0) + len(found)
            line.append(f"{''.join(str(p) for p in present) or '-'}:{len(found)}")
    print(f"  base {j}: hits by present set {' '.join(line)}, {time.time() - tj:.0f}s, "
          f"{len(seen)} distinct so far", flush=True)
hits = list(seen.values())
print(f"{geom.label()} stage 0 (bases {lo}..{hi - 1}, patterns <= {max_present}): {n_res} residuals, {n_pre} passed "
      f"the prefilter, {n_zero} zero residuals (rank-3 lifts, must be 0), {len(hits)} distinct rank-4 decompositions "
      f"with a hidden term, by presence size {per_pattern}; {time.time() - t0:.0f}s")
if hits:
    pats = {}
    for t in hits:
        info = dl.describe_decomposition(t, target / np.linalg.norm(target), 7)
        key = (tuple(sorted(info["supports"])), info["real"])
        pats[key] = pats.get(key, 0) + 1
    print(f"  support patterns (sorted supports, all real): {pats}")
    tp = [dl.term_from_vector(v, 2, 7) for v in hits[0]]
    print(f"  exact check of one: {dl.exact_verify(tp, geom.n, geom.k)}")
    with open(os.path.join(dl.HERE, "data", f"stage0_{which}_{lo}_{hi}_p{max_present}_hits.json"), "w") as f:
        json.dump([[dl.term_from_vector(v, 2, 7) for v in t] for t in hits], f)
print(f"total {time.time() - t0:.0f}s")
