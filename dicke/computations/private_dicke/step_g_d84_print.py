"""Print and exactly verify the rank-3 decomposition of D(8,4) found by
lifting, and try the next lifts: D(8,4) -> D(9,4) (other slice D(8,3)) and
D(7,3) -> D(8,3) (other slice D(7,2)); both must be empty since
chi(D(8,3)) >= chi(D(7,2)) >= 4 and chi(D(9,4)) >= chi(D(8,3))."""
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dicke_lib as dl  # noqa: E402

OUT = os.path.join(dl.HERE, "data")


def slices(n, k):
    v = dl.dicke_int(n, k) / np.sqrt(np.sum(dl.dicke_int(n, k)))
    half = 1 << (n - 1)
    return v[:half].astype(complex), v[half:].astype(complex)


z = np.load(os.path.join(OUT, "decs_D7_3_rank3_lifted.npz"))
d73 = [[z[key][:, j] for j in range(z[key].shape[1])] for key in z.files]
a, b = slices(8, 4)
s = np.linalg.norm(b)
d84, _ = dl.lift_all_to(d73, dl.dicke(8, 4), b / s, a / s, 7, 1, label="D(7,3) -> D(8,4)")
for terms in d84:
    params = [dl.term_from_vector(v, 2, 8) for v in terms]
    coeffs = dl.exact_verify(params, 8, 4)
    info = dl.describe_decomposition(terms, dl.dicke(8, 4), 8)
    print(f"D(8,4) rank 3, exact coefficients {coeffs}; real {info['real']}, CSS {info['css']}, "
          f"every term symmetric {info['term_symmetric']}, set symmetric {info['set_symmetric']}, "
          f"supports {info['supports']}")
    for t, c in zip(params, coeffs):
        print(f"    {c} * {json.dumps(t)}")
    # amplitude pattern of each term as a function of Hamming weight
    w = dl.weights(8)
    for v in terms:
        v = v / v[np.flatnonzero(np.abs(v) > 1e-9)[0]]
        pat = {}
        for m in range(9):
            vals = np.unique(np.round(v[w == m], 6))
            pat[m] = [complex(x) for x in vals]
        print("    weight -> amplitudes:", {m: [f"{x.real:+.0f}{x.imag:+.0f}i" for x in p] for m, p in pat.items()})
    with open(os.path.join(OUT, "D8_4_rank3.json"), "w") as f:
        json.dump({"terms": params, "coeffs": [str(c) for c in coeffs]}, f, indent=1)

a, b = slices(8, 3)                      # a = D(7,3), b = D(7,2); base slice 0
s = np.linalg.norm(a)
L, _ = dl.lift_all_to(d73, dl.dicke(8, 3), a / s, b / s, 7, 0, label="D(7,3) -> D(8,3)")
print(f"D(8,3): {len(L)} rank-3 lifts (must be 0)")
a, b = slices(9, 4)                      # a = D(8,4), b = D(8,3); base slice 0
s = np.linalg.norm(a)
L, _ = dl.lift_all_to(d84, dl.dicke(9, 4), a / s, b / s, 8, 0, label="D(8,4) -> D(9,4)")
print(f"D(9,4): {len(L)} rank-3 lifts (must be 0)")
