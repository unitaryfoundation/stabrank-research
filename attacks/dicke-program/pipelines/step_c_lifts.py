"""Slice-and-lift chain for W states from the complete list of rank-3
decompositions of W_5 (one per orbit of G_5 = <S_5, CZ_ij, S^{(x)5}, K_5,
conj>, every element of which fixes both slices W_5 and |00000>).

          W_6 = |0> W_5 + |1> |00000>   (base slice 0 = W_5, chi 3)
          W_7 = |0> W_6 + |1> |000000>  (base slice 0 = W_6, chi 3)

Each step lists every rank-3 decomposition of the larger state (one per
orbit of the slice-preserving symmetry group, deduplicated by term set) and
reports whether any exists. An empty list at the last step, with chi = 3
for both slice states established, proves chi >= 4 for the target.

The Dicke chain (D(6,2), D(7,2), ...) needs the smaller group G' that also
fixes D(5,2); it is in step_h_dchain.py.
"""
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
rows = [tuple(int(x) for x in line.split()) for line in open(os.path.join(OUT, "decs_W5_rank3_idx.txt"))]
rows = sorted(set(rows))
print(f"{len(rows)} rank-3 decompositions of W_5 (representatives), loaded in {time.time() - t0:.0f}s")

W5, D52 = dl.dicke(5, 1), dl.dicke(5, 2)
zero5 = np.zeros(32, dtype=complex)
zero5[0] = 1
base_decs = [[D[:, c] for c in cols] for cols in rows]

# structure of the W_5 decompositions
stats = {"real": 0, "css": 0, "term_symmetric": 0, "set_symmetric": 0}
supports = {}
for terms in base_decs:
    info = dl.describe_decomposition(terms, W5, 5)
    for key in stats:
        stats[key] += int(info[key])
    s = tuple(sorted(info["supports"]))
    supports[s] = supports.get(s, 0) + 1
print(f"W_5 rank-3 representatives: all-real {stats['real']}, all-CSS {stats['css']}, every term "
      f"symmetric {stats['term_symmetric']}, term set permutation-invariant {stats['set_symmetric']}; "
      f"supports {supports}")
terms_param = [dl.term_from_vector(v, 2, 5) for v in base_decs[0]]
coeffs = dl.exact_verify(terms_param, 5, 1)
print(f"W_5: exact check of representative {rows[0]}: {coeffs}")
for t, c in zip(terms_param, coeffs):
    print(f"    {c} * {json.dumps(t)}")


def targets(n, k):
    return dl.dicke(n, k)


def unnorm_slices(n, k):
    """(|0>-slice, |1>-slice) of D(n, k) scaled so that D(n, k) = |0> a + |1> b."""
    v = dl.dicke_int(n, k) / np.sqrt(np.sum(dl.dicke_int(n, k)))
    half = 1 << (n - 1)
    return v[:half].astype(complex), v[half:].astype(complex)


def report(name, n, k, decs):
    psi = targets(n, k)
    if not decs:
        print(f"{name}: NO rank-3 decomposition; chi({name}) >= 4")
        return
    stats = {"real": 0, "css": 0, "term_symmetric": 0, "set_symmetric": 0}
    supports = {}
    for terms in decs:
        info = dl.describe_decomposition(terms, psi, n)
        for key in stats:
            stats[key] += int(info[key])
        s = tuple(sorted(info["supports"]))
        supports[s] = supports.get(s, 0) + 1
    print(f"{name}: {len(decs)} rank-3 decompositions (representatives); all-real {stats['real']}, "
          f"all-CSS {stats['css']}, every term symmetric {stats['term_symmetric']}, term set "
          f"permutation-invariant {stats['set_symmetric']}; supports {supports}")
    tp = [dl.term_from_vector(v, 2, n) for v in decs[0]]
    co = dl.exact_verify(tp, n, k)
    print(f"{name}: exact check of one lift: {co}")
    for t, c in zip(tp, co):
        print(f"    {c} * {json.dumps(t)}")
    np.savez_compressed(os.path.join(OUT, f"decs_D{n}_{k}_rank3_lifted.npz"),
                        *[np.column_stack(t) for t in decs])


# ---- chain W
a6, b6 = unnorm_slices(6, 1)          # a6 = W_5 scaled, b6 = |00000> scaled
scale = np.linalg.norm(a6)
W6_decs, gap = dl.lift_all_to(base_decs, targets(6, 1), a6 / scale, b6 / scale, 5, 0,
                              label="W_5 -> W_6")
report("W_6", 6, 1, W6_decs)
if W6_decs:
    a7, b7 = unnorm_slices(7, 1)
    scale = np.linalg.norm(a7)
    W7_decs, gap = dl.lift_all_to(W6_decs, targets(7, 1), a7 / scale, b7 / scale, 6, 0,
                                  label="W_6 -> W_7")
    report("W_7", 7, 1, W7_decs)

print(f"total {time.time() - t0:.0f}s")
