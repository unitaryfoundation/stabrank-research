"""Controls for the lift code, the D(7,3) -> D(8,4) chain, and the
reality check across whole symmetry orbits.

Controls (4-qubit dictionary, complete rank-2 lists):
  D(4,2) -> D(5,2): chi stays 2, so lifts must exist and must reproduce the
                    unique rank-2 decomposition of D(5,2) (the |0>-slice is
                    D(4,2), the |1>-slice is W_4, with chi(D(4,2)) = 2 the base).
  W_4 -> W_5:       chi rises to 3, so no rank-2 lift may exist.

Chain: D(7,3) = |0> D(6,3) + |1> D(6,2) with base slice 1 (D(6,2), chi 3,
unique rank-3 decomposition up to symmetry); then D(8,4) = |0> D(7,4) +
|1> D(7,3) with base slice 1 (D(7,3), chi 3). No lift at the last step
gives chi(D(8,4)) >= 4, and Sym_0(8) - |0^8> - |1^8> gives <= 4.
"""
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


D4 = dl.load_dictionary(4)
# control 1: D(4,2) -> D(5,2)
pairs, _ = dl.all_decompositions_psi(dl.dicke(4, 2), D4, 2, [], verbose=False)
base = [[D4[:, c] for c in cols] for cols in pairs]
a, b = slices(5, 2)                      # a = D(4,2) part, b = W_4 part
s = np.linalg.norm(a)
L, _ = dl.lift_all_to(base, dl.dicke(5, 2), a / s, b / s, 4, 0, label="control D(4,2) -> D(5,2)")
assert len(L) >= 1, "control failed: D(5,2) has a rank-2 decomposition"
# control 2: W_4 -> W_5
pairs, _ = dl.all_decompositions_psi(dl.dicke(4, 1), D4, 2, [], verbose=False)
base = [[D4[:, c] for c in cols] for cols in pairs]
a, b = slices(5, 1)
s = np.linalg.norm(a)
L, _ = dl.lift_all_to(base, dl.dicke(5, 1), a / s, b / s, 4, 0, label="control W_4 -> W_5")
assert len(L) == 0, "control failed: W_5 has a rank-2 decomposition"
print("controls passed")

# chain D(6,2) -> D(7,3) -> D(8,4)
z = np.load(os.path.join(OUT, "decs_D6_2_rank3_lifted.npz"))
d62 = [[z[key][:, j] for j in range(z[key].shape[1])] for key in z.files]
a, b = slices(7, 3)                      # a = D(6,3), b = D(6,2); base slice 1
s = np.linalg.norm(b)
d73, _ = dl.lift_all_to(d62, dl.dicke(7, 3), b / s, a / s, 6, 1, label="D(6,2) -> D(7,3)")
info = [dl.describe_decomposition(t, dl.dicke(7, 3), 7) for t in d73]
print(f"D(7,3): {len(d73)} rank-3 decompositions (representatives); "
      f"real {sum(i['real'] for i in info)}, set symmetric {sum(i['set_symmetric'] for i in info)}, "
      f"supports {[sorted(i['supports']) for i in info]}")
np.savez_compressed(os.path.join(OUT, "decs_D7_3_rank3_lifted.npz"), *[np.column_stack(t) for t in d73])
if d73:
    a, b = slices(8, 4)                  # a = D(7,4), b = D(7,3); base slice 1
    s = np.linalg.norm(b)
    d84, _ = dl.lift_all_to(d73, dl.dicke(8, 4), b / s, a / s, 7, 1, label="D(7,3) -> D(8,4)")
    if d84:
        print(f"D(8,4): {len(d84)} rank-3 decompositions FOUND")
    else:
        print("D(8,4): NO rank-3 decomposition; chi(D(8,4)) >= 4, hence = 4")

# reality across orbits: S^{(x) n} is the only generator that can take a
# real term to a non-real one, so an orbit is entirely real iff the
# S^{(x) n} image of its representative is real.
for name, n, k, path in (("W_5", 5, 1, None), ("W_6", 6, 1, "decs_D6_1_rank3_lifted.npz"),
                         ("D(6,2)", 6, 2, "decs_D6_2_rank3_lifted.npz"),
                         ("D(7,3)", 7, 3, "decs_D7_3_rank3_lifted.npz")):
    if path is None:
        D5 = dl.load_dictionary(5)
        rows = sorted(set(tuple(int(x) for x in ln.split())
                          for ln in open(os.path.join(OUT, "decs_W5_rank3_idx.txt"))))
        decs = [[D5[:, c] for c in cols] for cols in rows]
    else:
        z = np.load(os.path.join(OUT, path))
        decs = [[z[key][:, j] for j in range(z[key].shape[1])] for key in z.files]
    S = dl.diag_gen(1j ** dl.weights(n))
    real_rep = real_orbit = 0
    for terms in decs:
        r0 = all(dl.describe_term(v, n)[1] for v in terms)
        r1 = all(dl.describe_term(S @ v, n)[1] for v in terms)
        real_rep += r0
        real_orbit += (r0 and r1)
    print(f"{name}: {len(decs)} representatives, {real_rep} real, {real_orbit} whose whole "
          f"symmetry orbit is real")
print(f"total {time.time() - t0:.0f}s")
