# Costing of an exact decision of S(7)

Date: 2026-10-04. Companion of `writeup/series/README.md` (Notes 2, 2d, 2e,
4) and of `RESULTS.md` in this directory. Design and cost estimates only;
no production run. The probe `s7_probe.py` ran on the laptop (one process
at nice 19); no Perlmutter node-hours were spent (PLAN.md row `sd-s7`).

Setting. S(m) is the least number of stabilizer states whose span contains
Sym_m (Note 2). Known for m = 7: S(7) <= 12 by the verified real list of
Note 2d (profile (5,2)), and S(7) >= 8 = dim Sym_7. Note 2's Problem asks
for S(7) in {8, ..., 12}.

## 1. S(7) >= 9 without computation

Suppose eight stabilizer states s_1, ..., s_8 span a space containing
Sym_7. Since dim Sym_7 = 8, the span is exactly Sym_7, so every s_i lies
in Sym_7 and is a permutation-symmetric stabilizer state. By Note 4
(Theorem 1 and Corollary 2) the permutation-symmetric stabilizer states on
n >= 3 qubits are eighteen vectors spanning V_n of dimension min(n + 1, 6);
for n = 7 this is 6 < 8. So Sym_7 is not contained in V_7 and no eight
stabilizer states span it: S(7) >= 9. This is the argument of Note 2 for
S(6) >= 8 with 7 in place of 6, and it gives S(m) >= m + 2 for every m >= 6.
The range for S(7) is therefore {9, 10, 11, 12}. (Not yet in the series:
Note 2 states S(7) >= 8 and Note 2d "the known lower bounds are S(m) >= m +
1 and S(7) >= 8"; both should be updated.)

## 2. Why the projected dictionary does not decide anything

The suggested route (classify the projections P_sym s of the 7-qubit
stabilizer states onto Sym_7 up to scalar, then ask whether r of them span
C^8) tests a necessary condition only. If Sym_7 is contained in
span(s_1, ..., s_r) then the projections span Sym_7, but the converse
fails: the projections spanning Sym_7 says nothing about the
non-symmetric parts of the s_i, which are what obstructs the span. The
condition is already satisfied at r = 8, where Section 1 shows the answer
is negative: of the twelve states of the verified certificate
`../spanning_certificates/candidate_m7_r12_real.json`, the first eight
have linearly independent projections (checked, `verify_independent.
expand_term` expansion, rank 8 of the 8 x 8 layer-sum matrix; six of the
twelve are themselves symmetric). So the projected dictionary cannot
exclude any r >= 8, and its construction (the layer sums of 8.1 x 10^10
states, see Section 3) would be the most expensive part of any design for
no gain. The S_7 symmetry acts trivially on projections (P_sym is
S_7-invariant), so it cannot be used to reduce the projected dictionary
either; it reduces the enumeration of the states themselves.

## 3. What an exact decision has to search: the excess structure

Let r >= 9 stabilizer states span a space W containing Sym_7, and let W be
their span. Then dim W >= 9 (if dim W = 8 then W = Sym_7 and Section 1
applies), so after discarding dependent states we may take the r states
linearly independent with dim W = r, and W = Sym_7 (+) U with dim U = r -
8, the excess. Every s_i has the form sigma_i + u_i with sigma_i in Sym_7
and u_i in U. The symmetric states among the s_i span at most V_7
(dimension 6), so at least r - 6 of the s_i are non-symmetric, and the
spanning condition is that the s_i span W, equivalently that the
non-symmetric parts u_i span U and the symmetric parts fill the two
missing directions of Sym_7 modulo V_7 (the coordinates g(1) - g(5) and
g(2) - g(6) of a weight function g, by Note 4, Corollary 2).

Excess one (r = 9). W = Sym_7 + C t_1 for any non-symmetric state t_1 in
the list. The decision is: over every non-symmetric stabilizer state t_1,
up to the symmetries of Sym_7 (S_7 and the diagonal single-qubit
Cliffords U^{(x)7}, 24 of them, which preserve Sym_7 and the set of
stabilizer states), compute every stabilizer state in W_1 = Sym_7 + C t_1
and the rank of that set; S(7) <= 9 iff some W_1 has rank 9, else S(7)
>= 10. Every stabilizer state in W_1 is determined by its values on nine
coordinates on which W_1 is determined (a 9 x 9 invertible restriction),
and those values are in {0, 1, i, -1, -i} up to a common scalar: 5^9
restrictions, (5^9 - 1)/4 = 488,281 up to the scalar, each reconstructed
on the 128 coordinates and tested for the stabilizer property (equal
moduli on the support, a power-of-two support, then the exact affine and
Z_4-quadratic test of Note 0). This is complete: it finds every
stabilizer state of W_1 exactly once. Note that at least three
non-symmetric states t_1, t_2, t_3 in W_1 are needed (V_7 contributes at
most six dimensions), pairwise congruent modulo Sym_7 after scaling, with
the two differences t_2 - a_2 t_1 and t_3 - a_3 t_1 independent modulo
V_7.

Excess two and three (r = 10, 11). W = Sym_7 + C t_1 + C t_2 is determined
by two non-symmetric states, independent modulo Sym_7; the same inner
step (5^10 restrictions, 2.4 x 10^6 up to scalar) decides each W. The
number of W to visit is the number of pairs (t_1, t_2) up to symmetry,
about 8.1 x 10^10 x 8.1 x 10^10 / (2 x 5040 x 24) = 2.7 x 10^16 for r =
10 (and triples for r = 11), which no reduction available here brings
within reach. Excess two is the "excess-2 lists" problem that the
W-product campaign abandoned for the same reason.

## 4. The enumeration of t_1 and its size

The number of stabilizer states on 7 qubits by support dimension d
(affine subspaces [7 choose d]_2 x 2^{7-d}, phases 4^d x 2^{d(d-1)/2}):

| d | affine supports | states |
|---|---|---|
| 0 | 128 | 128 |
| 1 | 8,128 | 32,512 |
| 2 | 85,344 | 2,731,008 |
| 3 | 188,976 | 96,755,712 |
| 4 | 94,488 | 1,548,091,392 |
| 5 | 10,668 | 11,186,208,768 |
| 6 | 254 | 34,091,302,912 |
| 7 | 1 | 34,359,738,368 |
| total | | 81,284,860,800 |

(The total equals 2^7 prod_{k=1}^{7} (2^k + 1).) The symmetry group H of
the problem is S_7 x C_1 with C_1 the 24 single-qubit Cliffords acting as
U^{(x)7}; |H| = 120,960. Orbit counts are at least 8.1 x 10^10 / 5040 =
1.6 x 10^7 under S_7 alone and at least 6.7 x 10^5 under H; the true
counts are larger by the nontrivial stabilizers (a factor 1.5 to 2 is the
usual outcome for such enumerations, and the states with d <= 3 contribute
little). No enumerator of 7-qubit stabilizer states up to S_7 or H exists
in the repository; the natural construction is by support class (affine
subspaces of F_2^7 up to S_7, a few hundred classes), then for full
support the graph of the quadratic form up to isomorphism (1,044 graphs on
7 vertices) with the linear form l in Z_4^7 modulo the graph's
automorphisms, and for smaller supports the restrictions of full-support
representatives to the coset classes, deduplicated by a canonical form
under S_7 (a brute-force canonical form costs 5,040 x 128 operations per
state, which is fine in C for 2 x 10^7 states and not in Python). This is
the main implementation item: one to two weeks, in C or C++ with a Python
driver, with the controls (the count of states per class against the
table above by orbit-stabilizer, and the 18 symmetric states found in
every W_1).

## 5. Measured probe and cost of the r = 9 decision

`s7_probe.py` (this directory) implements the inner step in numpy and runs
it on random t_1. Laptop (Apple M5 Pro, one process at nice 19), 21 random
states with d = 1, ..., 7 (seed 1):

| d | seconds per t_1 | stabilizer states in W_1 | rank |
|---|---|---|---|
| 1 | 10.4 to 11.3 | 19 (18 symmetric + t_1) | 7 |
| 2 | 5.1 to 6.3 | 19 or 20 (one companion in one case) | 7 |
| 3 to 7 | 5.0 to 5.2 | 19 | 7 |

The 18 symmetric states were recovered in every run (an assertion in the
probe), which checks the completeness of the restriction method; the one
companion found (d = 2) differs from t_1 by a vector of V_7 and does not
raise the rank. The time is the 488,281 x 9 x 128 complex reconstruction
plus the filters; in C this step is about 0.3 to 0.5 s (the same
arithmetic without the numpy temporaries), and the rank 6 + 1 = 7 of
every W_1 in the sample means that most items end at the filter.

Perlmutter cost (CPU nodes, 128 cores; one Perlmutter core is about 2.6
times slower than the laptop core on this kind of numpy code, from the
census-kernel comparison in NOTES 8.15), with the reduction by S_7 alone
or by H and a redundancy factor 1.5 in the representatives:

| representatives | per-item code | core-hours | node-hours |
|---|---|---|---|
| S_7, 2.4 x 10^7 | numpy, 13 s | 8.7 x 10^4 | 680 |
| S_7, 2.4 x 10^7 | compiled, 0.5 s | 3.3 x 10^3 | 26 |
| H, 1.0 x 10^6 | numpy, 13 s | 3.6 x 10^3 | 28 |
| H, 1.0 x 10^6 | compiled, 0.5 s | 140 | 1.1 |

plus the enumeration of the representatives (hours of one node at most)
and the controls. The decision of S(7) <= 9 against S(7) >= 10 is
therefore within 100 node-hours in either of the two cheaper
configurations (a compiled inner step with the S_7 reduction, or the
numpy inner step with the H reduction); the all-Python version with S_7
alone is not. The cost is dominated by implementation time, not compute.
A probe of the enumerator (count the H-orbit representatives for d <= 5
and the per-class redundancy) would fix the representative count before
the production design; it needs the canonical form and is not run here.

A structured alternative for r = 9: every companion t_2 of t_1 satisfies
t_2 - a t_1 in Sym_7, that is, two stabilizer states differ by a vector
constant on every Hamming layer; the supports and phases of such pairs are
tightly constrained (on every layer where the difference is nonzero the
layer lies inside the union of the two supports, and on the common support
the Z_4 phases differ by a fixed rule), so the pairs can be enumerated by
support pairs instead of by visiting every t_1. This would cut the compute
further, at the price of a completeness proof for the support analysis;
the brute-force design above needs none beyond the restriction argument.

## 6. Verdict

- S(7) >= 9 holds by the argument of Section 1 (to be added to Notes 2 and
  2d). S(7) in {9, 10, 11, 12}.
- The projected-dictionary route is not a decision procedure for any r >=
  8 (Section 2); it should not be built.
- r = 9 is decidable within 100 node-hours by the excess-one search of
  Sections 3 to 5 (estimate 1 to 30 node-hours of Perlmutter compute
  depending on the configuration), after one to two weeks of
  implementation (orbit enumerator with canonical forms, compiled inner
  step, controls). Its outcome is either a nine-state spanning set or
  S(7) >= 10.
- r = 10 and r = 11 are not decidable by this design (Section 3): the
  excess-two search visits about 10^16 pairs. Settling S(7) exactly
  therefore needs either the nine-state set to exist, or a structural
  statement about stabilizer states congruent modulo Sym_7 that cuts the
  excess-two search. S(7) is not decidable within 100 node-hours by the
  methods available now unless S(7) = 9.
