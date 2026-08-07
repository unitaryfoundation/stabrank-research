# Minimal witnesses and the telescoping construction candidate

2026-08-05. Cardinality-bounded SAT over the orbit (0,0,e1,e1,e2,e2)
at n = 5: the minimum total off-diagonal weight of a 6-family is
EXACTLY 10 (SAT at 10, UNSAT at 9). Minimal witness (0-indexed,
edges listed; diagonals in pairs):

    M1 = {03, 23}          (diag 0)
    M2 = {14, 23}          (diag 0)      Delta1 = {03, 14}  (2 disjoint)
    M3 = {24}              (diag e0)
    M4 = {13, 24}          (diag e0)     Delta2 = {13}      (1 edge)
    M5 = {13, 14}          (diag e1)
    M6 = {03}              (diag e1)     Delta3 = {03,13,14} (path 4-1-3-0)

Hand-verified pair-sum expansion (against the pair-sum identity):
  pair1 = x1x2x4 + x0x2x3 + x0
  pair2 = x0x2x4 + x2x4 + x0 + 1
  pair3 = x1x2x4 + x2x4 + x0x2x4 + x0x2x3
Every monomial occurs exactly twice except the constant 1 from
pair 2's unmatched-vertex term (x0+1 diagonal entry against the
matched pair {2,4}). Total = 1.

Extrapolative pattern (construction candidate for r(n) <= 2*ceil(n/2)):
pairs with common diagonals 0, e1, ..., em; differences of increasing
matching complexity (single edge, 2-matchings, paths); bases chosen so
the generated sub-matching minors cancel in pairs across the family,
with exactly one surviving constant. n = 3 is the degenerate instance
(two single-edge differences, minors x0 and x0+1). Next steps:
minimal witnesses at n = 6 (zero-diag) and n = 7 for the pattern's
scaling; then attempt the general telescoping design.

Machine artifact: family_sat.py --maxweight (CardEnc.atmost).

## Full minimal-solution-set enumeration at n = 5 (2026-08-05)

All weight-<=10 solutions in orbit (0,0,e0,e0,e1,e1): exactly 1536,
falling into 16 symmetry classes (coordinate perms fixing {0,1} and
{2,3,4} + matrix reordering), every class of orbit size 96. Common
skeleton across ALL classes:

- zero-diagonal pair base: the zero matrix (or a single edge);
- each e_j-pair base: a SINGLE edge inside the unmarked vertex set
  {2,3,4};
- pair differences satisfy Delta_0 = Delta_1 + Delta_2 (forced by T2
  since P = 0), realized minimally with |Delta_{e1}| = 1,
  |Delta_{e0}| = 2, |Delta_0| = 3, edges running between the marked
  set {0,1} and the unmarked set {2,3,4}.

Example (class 0): bases 0, {24}, {34}; differences {02,03,12},
{03,12}, {02}.

General ansatz for r(2m+1) <= 2m+2: m marked vertices carrying
diagonals e_0..e_{m-1} in pairs plus a zero pair; single-edge bases in
the (m+1)-vertex free part; small marked-to-free difference graphs
with the XOR relation; cancellation by the pair-sum telescoping.
Next: instantiate at n = 7 and check the 128 determinant sums
directly; if it verifies, prove the general telescoping identity.
Enumeration script: machine/enum_min.py.

## Minimal classes for all n <= 5, and the phase change (2026-08-05)

Minimal-weight solution classes (canonicalized):
- n = 3, N = 4: min weight 2, ONE class: {0, E12, D_e0, D_e0 + E12}.
  This is a 2-FLAT: base 0, directions U1 = E12, U2 = D_e0.
- n = 4, N = 4 (zero diag): min weight 4, ONE class:
  {0, E01, E01 + E23, E23}, the 2-flat spanned by two disjoint edges.
  Sum = iterated difference Delta_{E01} Delta_{E23} det = the minor on
  the empty complement = 1, i.e., the doubling identity applied twice.
- n = 5, N = 6: min weight 10, 16 classes, pair-union (1-flat)
  telescoping structure (see above), NOT a flat (6 is not a power of 2).

Interpretation: for n <= 4 the minimal families are affine FLATS and
the mechanism is iterated doubling, which produces family sizes 2^k.
This is exactly why r(n) = 2^ceil(n/2) and r(n) = 2*ceil(n/2) agree
for n <= 4 and why the exponential conjecture could only die at n = 5:
the flat mechanism caps out and the telescoping pair mechanism takes
over. The two known constructions are the k-flat (multiplicative,
size 2^k) and the pair-telescope (additive, size 2m + 2); minimal
families interpolate: flats up to n = 4, pair unions from n = 5.

Recursion status: multiplicative recursion (doubling, r(n) <=
2r(n-2)) is proved. The additive recursion (+2 coordinates, +2
matrices: one new pair) is the ansatz; the n = 7 minimal-weight
descent is running to test whether n = 7 minimal classes contain an
n = 5 class as a sub-block, which would exhibit the inductive step
explicitly.

## QUEUED (owner-approved, 2026-08-05): the lift experiment

Once n = 7 concludes (box exclusion campaign + minimal-witness
descent/ansatz comparison), run the lift experiment: take the minimal
r(n) skeletons at n = 4, 5 and attempt to lift them to genuine
full-support quadratic-phase decompositions of F_n = omega_8^{|z|}
with coefficients in Q(i)/omega_8 (exact linear algebra: fix the
dictionary terms matching the skeleton, solve for coefficients).
Outcomes: a lift => frank3(F_n) linear upper bounds (deflationary
answer to the program's central finite question, kills the growth
engine); an obstruction => proof that frank3 hardness is invisible
mod 2 and lives in the phase level, sharpening lower-bound
methodology. Either outcome reshapes the RELFAC priority.

## n = 6 sample census (2026-08-06): even-n skeleton confirmed

Boundary status: weight <= 11 provably UNSAT; weight 14 SAT; minimum
in {12, 13, 14} (boundary instances resist 2h attempts). Census from
a 3000-solution sample at weight <= 14: 7 symmetry classes. Class-0
anatomy (zero diagonals throughout, as forced at even n):

    pairs (M3,M6), (M1,M4), (M2,M5) with differences
    D1 = {01}, D2 = {02,15}, D3 = {01,02,15} = D1 + D2,
    bases: {24,35}, empty, {03,14} (small matchings).

Identical telescoping shape to the n = 5 minimal classes: three
pairs, difference sizes 1, 2, 3 with XOR closure, sparse matching
bases. The construction ansatz is now confirmed at both parities.
n = 8 prediction: four pairs, zero diagonals, differences with XOR
closure and sizes growing 1,2,3,(4ish), bases small matchings on the
vertices missed by the differences. Next: ansatz-constrained SAT at
n = 8 (d=0-only ANF table), then the lift experiment.

## n = 8 witness search: INCONCLUSIVE (2026-08-06)

Zero-diagonal 8-family search at n = 8: SAT with a 50M-conflict budget
returned UNKNOWN (not UNSAT), and direct sampling of 200,000
telescoping-ansatz candidates (4 pairs, difference sizes 1/2/3/XOR,
random small-matching bases) found no family. So r(8) <= 8 is NOT
established; the honest status is r(8) in [6, 12] with 12 from the
doubling bound r(8) <= 2 r(6).

This is a live risk to the linear conjecture, not just a compute
shortfall: if no 8-family exists at n = 8, then r(8) >= 10 and
r(n) = 2*ceil(n/2) is FALSE. The random ansatz search failing is weak
evidence (the n=5 solution density was ~1536 of 2^60, so sampling
would be expected to miss), but the SAT UNKNOWN plus the sampling miss
together mean the construction has NOT been confirmed at the first
even case where flats cannot produce the linear size (8 is a power of
two, so a flat family at n = 8 has size 16, not 8).

Priority correction: confirming or refuting an 8-family at n = 8 is
now more informative than any further n <= 7 work, since it decides
the linear conjecture's fate at the first case that separates the two
mechanisms.

## n = 8 RESOLVED: witness found (2026-08-07)

The diversified SAT fleet (12 clause-shuffled instances on UNATCO)
found a zero-diagonal 8-family at n = 8 after ~7 hours; one instance
hit, verified in-script against the definition and independently in
exact sympy arithmetic (machine/verify8.py; all 256 x). So

    r(8) <= 8,  r(8) in {4, 6, 8},

and the linear formula r(n) = 2*ceil(n/2) survives its designated
stress test: 8 is a power of two, where the flat mechanism can only
produce size 16, so this witness is necessarily of non-flat type.
The earlier failures (4h single SAT, 200k ansatz samples) reflect
search hardness, not nonexistence. Witness stored in
machine/verify8.py. The lower half (excluding 4- and 6-families at
n = 8) remains out of computational reach; the linear conjecture's
lower direction above n = 7 stays with the hand-theorem program.
Fleet stopped; box idle again.
