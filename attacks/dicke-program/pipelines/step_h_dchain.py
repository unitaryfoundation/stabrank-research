"""The D chain, redone with the correct symmetry group.

The W_5 representatives in data/decs_W5_rank3_idx.txt are one per orbit of
G_5 = <S_5, CZ_ij, S^{(x)5}, K_5, conj> (K_5 = product of all CZ). For the
lift to D(6,2) = |0> D(5,2) + |1> W_5 the base symmetries must also fix the
other slice D(5,2) up to phase, and a single CZ_ij does not. The allowed
group is G' = <S_5, S^{(x)5}, K_5, conj>, and G_5 = C G' with C = <CZ_ij>
normal in G_5, so {c . dec : c in C} meets every G'-orbit inside G_5 . dec.
For c diagonal with c^2 = 1 and c W_5 = W_5, the lifts of c . dec are
(I (x) c) applied to the solutions of the twisted equation
    sum_i d_i mu_i Q_i u_i = c D(5,2),
so one option table per representative serves all 1024 twists.

The lifted lists are complete modulo the induced group, whose elements
h = A (x) g' fix D(6,2), and for each of them Z^s (x) I times h fixes W_6,
so they extend to slice-preserving Clifford symmetries of D(7,2) and of
D(7,3) (checked in the notes); the next lifts are therefore complete too.

Steps: W_5 -> D(6,2) [twisted], D(6,2) -> D(7,2) (other slice W_6),
D(6,2) -> D(7,3) (base slice 1, other slice D(6,3)), D(7,3) -> D(8,4)
(base slice 1, other D(7,4)), D(7,3) -> D(8,3) (base slice 0, other D(7,2)).
"""
import itertools
import json
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402

OUT = os.path.join(dl.HERE, "data")
t0 = time.time()


def slices(n, k):
    v = dl.dicke_int(n, k) / np.sqrt(np.sum(dl.dicke_int(n, k)))
    half = 1 << (n - 1)
    return v[:half].astype(complex), v[half:].astype(complex)


def report(name, n, k, decs, save):
    psi = dl.dicke(n, k)
    if not decs:
        print(f"{name}: NO rank-3 decomposition; chi({name}) >= 4")
        return
    stats = {"real": 0, "css": 0, "term_symmetric": 0, "set_symmetric": 0}
    supports = {}
    S = dl.diag_gen(1j ** dl.weights(n))
    real_orbit = 0
    for terms in decs:
        info = dl.describe_decomposition(terms, psi, n)
        for key in stats:
            stats[key] += int(info[key])
        s = tuple(sorted(info["supports"]))
        supports[s] = supports.get(s, 0) + 1
        real_orbit += info["real"] and all(dl.describe_term(S @ v, n)[1] for v in terms)
    print(f"{name}: {len(decs)} rank-3 decompositions (representatives); all-real {stats['real']} "
          f"(whole orbit real {real_orbit}), all-CSS {stats['css']}, every term symmetric "
          f"{stats['term_symmetric']}, term set permutation-invariant {stats['set_symmetric']}; "
          f"supports {supports}")
    tp = [dl.term_from_vector(v, 2, n) for v in decs[0]]
    co = dl.exact_verify(tp, n, k)
    print(f"{name}: exact check of one: {co}")
    np.savez_compressed(os.path.join(OUT, save), *[np.column_stack(t) for t in decs])


D = dl.load_dictionary(5)
rows = sorted(set(tuple(int(x) for x in ln.split())
                  for ln in open(os.path.join(OUT, "decs_W5_rank3_idx.txt"))))
base_decs = [[D[:, c] for c in cols] for cols in rows]
W5 = dl.dicke(5, 1)
a, b = slices(6, 2)                     # a = D(5,2) part, b = W_5 part (base slice 1)
s = np.linalg.norm(b)
base_t, other_t = b / s, a / s

# the 1024 twists c in C = <CZ_ij>, as sign vectors on 5-bit strings
x = np.arange(32)
bits = [(x >> (4 - j)) & 1 for j in range(5)]
pair_par = [bits[i] * bits[j] for i, j in itertools.combinations(range(5), 2)]
twists = []
for mask in range(1 << 10):
    e = np.zeros(32, dtype=int)
    for t, pp in enumerate(pair_par):
        if (mask >> t) & 1:
            e += pp
    twists.append((-1.0) ** e)
others = [c * other_t for c in twists]
for c in twists:
    assert np.allclose(c * base_t, base_t)

seen = {}
gap = float("inf")
target6 = dl.dicke(6, 2)
for terms in base_decs:
    d, res = dl.fit(np.column_stack(terms), base_t)
    assert res < 1e-9
    results = dl.lifts_to_targets(terms, d, others, 5, 1)
    for c, (found, g) in zip(twists, results):
        gap = min(gap, g)
        for lifted in found:
            actual = [np.concatenate((c * v[:32], c * v[32:])) for v in lifted]
            _, res = dl.fit(np.column_stack(actual), target6)
            assert res < 1e-8, res
            for v in actual:
                dl.term_from_vector(v, 2, 6)
            seen.setdefault(dl.dec_key(actual), actual)
d62 = list(seen.values())
print(f"W_5 -> D(6,2) with 1024 twists: {len(d62)} distinct rank-3 decompositions of D(6,2); "
      f"rejected assignments miss by at least {gap:.2e}; {time.time() - t0:.0f}s", flush=True)
report("D(6,2)", 6, 2, d62, "decs_D6_2_rank3_lifted.npz")

# D(6,2) -> D(7,2): base slice 0 (D(6,2)), other W_6
a, b = slices(7, 2)
s = np.linalg.norm(a)
d72, _ = dl.lift_all_to(d62, dl.dicke(7, 2), a / s, b / s, 6, 0, label="D(6,2) -> D(7,2)")
report("D(7,2)", 7, 2, d72, "decs_D7_2_rank3_lifted.npz")

# D(6,2) -> D(7,3): base slice 1 (D(6,2)), other D(6,3)
a, b = slices(7, 3)
s = np.linalg.norm(b)
d73, _ = dl.lift_all_to(d62, dl.dicke(7, 3), b / s, a / s, 6, 1, label="D(6,2) -> D(7,3)")
report("D(7,3)", 7, 3, d73, "decs_D7_3_rank3_lifted.npz")

if d73:
    a, b = slices(8, 4)                 # base slice 1 (D(7,3)), other D(7,4)
    s = np.linalg.norm(b)
    d84, _ = dl.lift_all_to(d73, dl.dicke(8, 4), b / s, a / s, 7, 1, label="D(7,3) -> D(8,4)")
    report("D(8,4)", 8, 4, d84, "decs_D8_4_rank3_lifted.npz")
    a, b = slices(8, 3)                 # base slice 0 (D(7,3)), other D(7,2)
    s = np.linalg.norm(a)
    d83, _ = dl.lift_all_to(d73, dl.dicke(8, 3), a / s, b / s, 7, 0, label="D(7,3) -> D(8,3)")
    report("D(8,3)", 8, 3, d83, "decs_D8_3_rank3_lifted.npz")
print(f"total {time.time() - t0:.0f}s")
