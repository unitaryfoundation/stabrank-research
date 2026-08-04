# Sanctioned machine artifacts

The repo's standing directive is reasoning-only; these scripts are the
explicitly sanctioned computational campaign of 2026-08-04 (owner
request: "what are the next computational steps for you to run to prove
this bound"). They verify Theorem R5 and decide r(5) = 6; see
staircase-r5.md §7 for the results and the hand-checkable witness.

- `r5_verify.c`: independent verification of Theorem R5 by affine-space
  reduction over all 1024 diagonal configurations. Build and run:
  `gcc -O2 -o r5_verify r5_verify.c && ./r5_verify`.
- `canon.c`: canonical diagonal-orbit enumerator for the r(n) family
  search. `gcc -O2 -o canon canon.c && ./canon <n> <N> <outfile>`.
- `family_sat.py`: parameterized N-family SAT search (constraints by
  ANF interpolation of determinant evaluations, CaDiCaL via python-sat;
  every model re-verified against the original definition).
  `uv run family_sat.py <n> <N> [orbitfile]`.
- `verify_6family.py`: standalone sympy check of the r(5) = 6 witness.
  `uv run verify_6family.py`.
