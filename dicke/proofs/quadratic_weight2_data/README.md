# Data for `quadratic_weight2.tex`

Scripts and logs behind the note on sector counting, common symmetries,
and the one-step reduction for chi(W_a (x) W_b). All inputs are the exact
decompositions stored in `proofs/w_tensor_w_data` (cells (3,3), (4,4),
(3,6), (4,6), (5,5)); the conventions (left side = high a bits) are those
of that directory.

- `stabtools.py`: exact recognition of a stabilizer vector (flat support,
  Z_4-quadratic phase), exact coefficient fit over Q(i), slices along the
  left side, F_2 linear algebra helpers.
- `show_all.py` / `show_all.log`: every stored decomposition in the slice
  picture of Lemma 1 (coefficient, dimension, layer block, bidegrees,
  L-flat, and the slices with their Z_4 phases).
- `sector_stats.py` / `sector_stats.log`: Lagrangians of the terms, the
  marginal groups S_k^L and S_k^R and their intersections over the
  decomposition, and the largest number of terms sharing one Pauli
  operator with a weight-two X-part on one side with equal eigenvalue.
- `kstar_table.py` / `kstar_table.log`: for every (u, v) with u of even
  weight on each side and both signs, the drop r - dim span{Pi s_k} and
  the number of annihilated terms, restricted to u_L != 0 and to
  u_R != 0 (Table 1 of the note); also the direct count of the Pauli
  support of psi_{a,b} at (3,3), (3,4), (4,4) against the closed formula.
- `drop_profile.py` / `drop_profile.log`: histogram of drops over all such
  projections; the only projections with drop r are the three elements of
  the symmetry group with the annihilating sign.
- `sector_check.py` / `sector_check.log`: the sector inequalities for 200
  random isotropic groups S of dimension at most four per decomposition.

Interpreter: `/Users/vincent.russo/Projects/genesis/stabrank/.venv/bin/python`
(numpy). Rank decisions use floating point with tolerance 1e-8 on
Gaussian-integer vectors of dimension at most 1024; every other decision
is exact. Running times: under two minutes per script, except
`kstar_table.py` and `drop_profile.py` (about one minute per cell at
n = 10).
