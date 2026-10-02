# Data for `w_product_additive.tex`

Exact decision of chi(psi) <= 3 for vectors on at most five qubits, used to
prove gamma(3,4) = chi(g_2 (x) g_3) = 4.

- `stabdict.py`: complete dictionary of n-qubit stabilizer states (n <= 5),
  generated from the canonical form of Note 0 and checked against the count
  2^n prod (2^j + 1); sorted 64-bit hash with exact re-check of the encoded
  vector. `python stabdict.py 5` prints the count (2,423,520).
- `rank3.py`: the search of Proposition 8 of the note (cases (i)-(iii)), the
  fiber enumeration T(w, Q, eps), the exhaustive two-term enumeration, and
  the one-parameter candidate set. `python rank3.py gg_2_3 rank3` is the
  main run (about 50 s, 0.9 GB); `python rank3.py NAME rank2` decides
  chi <= 2. Targets: `g_M`, `gg_A_B`, `w_M`, `ww_A_B`, `rand_N_K_SEED`.
- `slicelift.py`: the second certificate (slice along the last qubit of the
  g_3 factor, all three-term decompositions of g_2 (x) g_2, all lifts).
- `randtest.py N TRIALS SEED`: completeness test on random rank-<= 3 vectors
  (150 trials on 4 qubits with seed 11, 60 on 5 qubits with seed 12, no
  failures).
- `unit_special.py`: the two-term enumeration lists (|0> - |1>) + 2|1> for
  the stabilizer state |0> + |1>.
- `show33.py`: prints the two three-term decompositions of g_2 (x) g_2.
- `gg_2_3.log`, `slicelift.log`: outputs of the two certificates.

Interpreter: `/Users/vincent.russo/Projects/genesis/stabrank/.venv/bin/python`
(numpy). All runs at nice 19, under 1 GB, under one minute each.
