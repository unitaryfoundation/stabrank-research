# staircase-r6: r(6) = 6 [MACHINE-DECIDED, 2026-08-04]

Continuation of staircase-r5.md; same sanctioned machine campaign
(scripts in `machine/`). Result:

    r(6) = 6,  so  r(1..6) = 2, 2, 4, 4, 6, 6  =  2⌈n/2⌉ throughout.

## Upper bound: an explicit 6-family at n = 6

All-zero diagonals. Witness (row a, position b = entry M[a][b]):

    M₁ = 000010 000011 000110 001001 111000 010100
    M₂ = 011111 101000 110110 101000 101000 100000
    M₃ = 000001 000100 000101 011000 000000 101000
    M₄ = 000000 000010 000010 000000 011000 000000
    M₅ = 011000 101001 110000 000001 000001 010110
    M₆ = 000100 000100 000111 111000 001001 001010

Found by SAT (`machine/family_sat.py`) at the first of 218 canonical
diagonal orbits (2²⁴ raw zero-sum configurations, `machine/canon.c`);
verified against Σ_i det(M_i + diag x) = 1 for all 64 x by two
independent implementations (bit-level Gaussian elimination;
`machine/verify_6family_n6.py` in exact sympy arithmetic). That a
zero-diagonal witness exists at n = 6 but cannot at odd n (odd
alternating determinants vanish) matches the even/odd staircase shape.

## Lower bound: no 4-family at n = 6

No 2-family for any n ≥ 3 by hand: the pair constraints alone force
M₂ = M₁, killing the top constraint. The 4-family exclusion is
exhaustive over the 23 canonical diagonal orbits of the 2¹² zero-sum
quadruples, in three tiers (SAT was abandoned here: XOR-heavy Tseitin
CNF makes UNSAT instances resolution-hard; the replacement is
enumeration, which needs no proof search at all):

1. Sixteen orbits with free dimension ≤ 29 after eliminating the
   linear (|T| ≤ 3) constraints: bitsliced enumeration of the full
   solution space, checking every nonlinear constraint at 64
   assignments per word (`machine/kill4.c`). Zero solutions.
   The same binary reproduces the known answers at n = 3, 4 (families
   exist, re-verified witnesses) and n = 5 (zero solutions: a third
   independent verification of Theorem R5).
2. Six orbits with free dimension 35: same enumeration, sharded
   across cores. Zero solutions.
3. The all-zero-diagonal orbit (free dimension 45): the D₀ reduction
   (`machine/zero6.c`). With zero diagonals the constraints are
   Pfaffian identities; writing B = A + D₀, C = A + K, the |T| = 4
   layer says exactly K ∈ ker L(D₀) for an explicit 15×15 system, and
   the top constraint becomes φ_K(A) = 1 with φ_K affine in A. The
   count reduces to 2¹⁵ kernel computations. Validated by reproducing
   kill4's independent exhaustive count at n = 4 zero-diagonal
   (129024 solutions) through the identical code path. At n = 6:
   zero solutions.

## The zero-diagonal case is one lemma away from a hand proof

The reduction in tier 3 is fully analytic except for one fact. The
affine linear part of φ_K is Σ_g a_g β_{T_g}(D₀, K), where T_g is the
complementary 4-set of edge g; each coefficient vanishes because
K ∈ ker L(D₀). What remains is the constant term, and the exclusion is
equivalent to:

**Lemma (Pfaffian additivity, n = 6).** If β_T(D₀, K) = 0 for every
4-subset T (all mixed perfect-matching sums vanish locally), then
Pf₆(D₀ + K) = Pf₆(D₀) + Pf₆(K).

Machine-established over all 2³⁰ pairs (implicitly, via the validated
D₀ computation, which checks exactly this through the φ_K constants).
A Nullstellensatz certificate with multipliers of degree ≤ 1 does not
exist (`machine/cert.py`, exhaustive linear-algebra search including
constant terms), so a hand proof needs either quadratic multipliers or
an idea; the vertex-expansion identity
Pf(D₀+K) + Pf(D₀) + Pf(K) = Σ_{f ∋ v} [d_f Pf_{T_f}(K) + k_f Pf_{T_f}(D₀)]
(valid for every vertex v, using the hypothesis on the five T_f at v)
shows the obstruction R_v is independent of v, which a proof could
exploit. Open.

The same two-step reduction generalizes verbatim to any even n (the
coefficient of a_g uses the size-(n-2) constraints, which the system
provides), so a general Pfaffian additivity lemma would kill all
zero-diagonal 4-families at even n by hand.

## Consequences

- The linear formula r(n) = 2⌈n/2⌉ now fits all six known values and
  has survived its two designated stress tests (n = 5 and n = 6,
  where the refuted 2^⌈n/2⌉ predicted 8 in both cases).
- Product-bound gap at n = 7: r(7) ≤ r(6)r(1) = r(5)r(2) = 12, while
  the linear formula predicts 8. An explicit 8-family at n = 7 would
  close the upper side; a 6-family exclusion at n = 7 (needed for
  r(7) = 8) is beyond the current enumerator (free dimension ~70) and
  likely needs the structural theorem behind R5.
- For the quasi-polynomial program: linear r(n) caps the plain
  staircase route at linear lower bounds. The growth, if it exists,
  must come from the derived/depth-capped variants (r_der) or the
  RELFAC side. Next mathematical work should go there; next machine
  work is the r(7) data point.
