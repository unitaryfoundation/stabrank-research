# Proof audit: Appendices D to G and their Section 2 statements

File: `main.tex` at commit `aa2017f` (4178 lines, working tree clean at
14:35). The file was edited and committed seven times while the audit
ran; the changes inside Appendices D to G were renamings (hyp, eta, S_n
for L_n, Gamma_n for K_n, J_4 and J_5 for the symmetry groups, chi_F and
chi_W for the minima, "stabilizer state" for "stabilizer ray") and
re-wrapping, and every proof was re-checked against the diff. Line
numbers refer to `aa2017f`. Read-only audit; nothing in the paper was
changed.

Method. Every statement was compared with its Section 2 form, every proof
was read line by line, and every explicit identity was recomputed in exact
arithmetic (`uv run --with numpy --with sympy`, scripts in the session
scratchpad: `audit_witnesses.py`, `stablib.py`, `audit_g2g2.py`). The
stabilizer test used is the canonical-form test of Equation (canonical):
affine support, equal moduli, and the phase function recovered from a basis
and its pairwise sums and then checked at every point. Independently of the
paper's records I also regenerated the dictionaries S_3 and S_4 (1080 and
36720 states, matching N_n), counted the two-term decompositions of w_3,
w_4, d_{4,2}, counted the orbits of the order-384 group of Appendix G on
S_4, scanned the spans of the six two-term covers of delta_{4,2} for
stabilizer states, and enumerated the three-term decompositions of
g_2 (x) g_2. Computations that live only in the project's records (S_5,
the 102 triples of w_5, the lifts at (6,2) to (9,4), the 257^3 scan, the
(3,4) and (4,4) lists, the D72 batches) were audited as prose only.

Tags: ERROR (proof wrong or statement false), GAP (step missing or
unjustified), MISMATCH (Section 2 and appendix differ), UNCLEAR (correct
but hard to follow).

## Appendix D (lines 2567 to 2892)

- Proposition cor:pascal (645; proof 2571). VERIFIED. Both slices are
  Dicke indicators for 1 <= k <= n-1; Lemma lem:projections applies.
- Theorem thm:layerconst (680; proofs 2587, 2626). VERIFIED. The packing
  bound, the chain limsup <= inf_hyp <= inf_v <= liminf, and the product
  inequality (infimum of a product of nonnegative quantities over
  independent choices) are correct. UNCLEAR (686): `1/sup eff_k` needs the
  convention 1/infinity = 0 stated once. UNCLEAR (2581 to 2584): the cited
  packing theorem is for matchings in regular hypergraphs with small
  codegrees; one sentence should say that hyp-packings of K_n^(k) are the
  case of the auxiliary hypergraph whose vertices are the k-sets and whose
  edges are the copies of hyp.
- Proposition prop:records (703; proof 2644). VERIFIED. Equation (tile36)
  recomputed exactly: 36 edges, three stabilizer terms; restriction to
  x_8 = 0 gives delta_{7,3}; 3/36 = 1/12, (3/16)^2 = 9/256,
  (3/16)(1/12) = 1/64, (3/16)^3 = 27/4096.
- Lemma lem:projsep (2688). VERIFIED. (`supp` of a general vector is used
  without a definition in Appendix A; cosmetic.)
- Lemma lem:pairing (2715). VERIFIED. Forward reference to Equation (W) of
  Appendix E at 2729; cosmetic.
- Lemma lem:oddhyper (2735). VERIFIED. U maps the odd class onto
  {x_n = 1} and Lambda_{n,1} onto (Lambda_{n-1,1} x {1}) u {(0,1)}.
- Lemma lem:xsparse (2763). VERIFIED. Equation (xsparse) and the three
  branches checked; the branch a-bar = 0 uses Lemma lem:oddhyper with the
  arbitrary zeta = 1 + epsilon theta, which is why zeta is there.
- Theorem thm:W (740; proof 2821). VERIFIED. The recursion
  chi(g_n) >= min(n+1, chi(g_{n-2}) + 1) with chi(g_0) = chi(g_1) = 1
  gives floor(n/2) + 1; chi(w_n) = chi(g_{n-1}) = ceil(n/2); the weighted
  form's recursion chi_F(m) >= min(m, chi_F(m-2) + 1) with
  chi_F(1) = chi_F(2) = 1 gives ceil(m/2). The step "F_{m-1} restricts to
  F_{m-2}" covers the branch a-bar = 0. Section 2 statement matches. (The
  upper bound chi_F(m) <= ceil(m/2) at 2848 is not used.)
- Corollary thm:linear (753; proof 2882). VERIFIED. Restricting k-1
  coordinates to 1 leaves w_{n-k+1}; all table values recomputed.

## Appendix E (lines 2893 to 3309)

- Witnesses (W) n = 4..8, symmetric w_5, (rank2), (six), (chain), (d72),
  (d83), (d82) (2895 to 2994). VERIFIED by exact computation: every
  identity sums to the stated delta_{n,k} and every term passes the
  canonical-form stabilizer test; term counts 2,3,3,4,4 / 3 / 2,2 / 3,2 /
  3,3 / 6 / 6 / 6 as stated. The remark (3095) that there are
  1 + 4 x 2^{n-1} options per term is consistent with the 129, 257, 65
  used later.
- Lemma lem:slice (3012). VERIFIED. Item 2: the X-parts of the Lagrangian
  are exactly the direction space, and Equation (slice-shift) gives
  v = mu X^alpha Z^{z'} u. Item 3: the controlled Pauli is Clifford (a sign
  in P is a Z on the control). Item 4 and the equivalence are correct.
- Proposition prop:exact (3112; description 3134).
  (a) VERIFIED: N_3 = 1080, N_4 = 36720, N_5 = 2423520 by the formula; S_3
  and S_4 regenerated independently with these counts.
  (b) VERIFIED for w_3 (6), w_4 (15), d_{4,2} (6) by an independent
  enumeration; the w_5 (none) and d_{5,2} (one) counts were not
  recomputed (record only). The residue criterion is correct. UNCLEAR
  (3179): say that a zero residue means s in Span(delta, s_i), which is
  either s parallel to s_i or a two-term decomposition, excluded for w_5.
  (c) VERIFIED as a reduction. Every generator fixes delta_{5,1} up to a
  fourth root of unity; a decomposition containing an orbit member is
  G_5-conjugate to one containing the representative.
  (d) VERIFIED as a reduction. The ratios 1, -i, -1, 1 of the scalars on
  delta_{5,1} and delta_{5,2} under permutations, S^{x5}, Gamma_5, kappa
  are correct; D_5 (the CZ group, order 2^10) is normal, G_5 = J_5 D_5,
  and conjugating the Pauli operators by nu in the lift equation is sound.
  The chains (7,3), (8,4), (8,3), (9,4) each slice onto a base of rank 3
  with a unique decomposition, so Lemma lem:slice item 4 applies.
- Theorem thm:d72 (992; proof 3244). VERIFIED as prose: rank 3 is excluded
  by the unique base at (6,2) and the 257^3 lift scan; rank 4 by
  Appendix G (see below). Section 2 statement matches.
- Corollary cor:propagate and Theorem thm:table (998, 977; proof 3278).
  VERIFIED. d_{7,2} is the x_1 = 0 slice of d_{8,2} and the x_1 = 1 slice
  of d_{8,3}; d_{8,3} is the x_1 = 1 slice of d_{9,4}. Table values and the
  Pascal-figure sentence (strictness at w_5, w_7, d_{7,2}) recomputed.
- Certificates paragraph (3290 to 3309). VERIFIED, consistent with
  Appendix A's list and with Appendix G.

## Appendix F (lines 3310 to 3959)

- Theorem thm:tile16 (811; proof 3320). VERIFIED by exact computation:
  16 edges, three stabilizer terms, restriction x_7 = 1 equals
  delta_{6,1}; 3/32 and 3/16 consistent with Equation (tiling).
- Proposition prop:bipartite (858; proof 3343). VERIFIED.
- Theorem thm:sandwich (865; proof 3368). VERIFIED. gamma(ab,ab) <=
  ab gamma(a,b), c* <= c**/2, c* >= c**/4, and the limit via
  m = qa + r with 2r ceil(m/2) <= a(m+1).
- Proposition prop:gamma-small (842; proof 3415). VERIFIED; Equation
  (w3w3) recomputed exactly.
- Lemma lem:block33 (3460). VERIFIED; both forms of Equation (block33) and
  the five-term psi_{3,6} identity recomputed exactly. UNCLEAR (3454):
  r_A is defined with "zero right part" as a vector on all n qubits, but
  is then used as a factor in r_A (x) r_B; define it on L (respectively R).
- Lemma lem:symmetry (3506). VERIFIED.
- Theorem thm:wproduct item 1 (890; proof 3542). VERIFIED. The four
  enumerated cases checked: m_j <= 2 (beta unchanged), all basis vectors
  (prod m_j >= sum m_j >= beta), and the projection-plus-restriction step
  (Q commutes with every Z_{B_j}, so some block carries two X-positions,
  Q phi vanishes on x_p = x_q = 0, and beta drops by exactly 1). UNCLEAR
  (3563): after restricting the coordinates of B_j they are deleted;
  "tensored with a basis vector on B_j" is a leftover.
- Item 2 (proof 3820). VERIFIED.
- Item 3, gamma(3,3) = 3. VERIFIED. The count of exactly two three-term
  decompositions of psi_{3,3} is confirmed by my own enumeration (see the
  computation note).
- Item 3, gamma(3,4) = 4 (3830 to 3864). VERIFIED as a reduction: Equation
  (reduce) checked (U_m delta_{m,1} = g_{m-1} (x) |1>), |supp| = 12,
  chi(g_2 (x) g_2) = 3 so all three terms are visible on the slice, and
  2 x 65^3 lift patterns. UNCLEAR (3844): "exact for entries of modulus
  at most 8" needs the one-line reason (a 2 x 2 minor of such entries has
  modulus below the prime); UNCLEAR (3846): the images under U_3 (x) U_3
  carry two |1> factors that must be dropped.
- Item 3, gamma(4,4) = 4 (3865). VERIFIED. MISMATCH (917 versus 3865):
  Section 2 says gamma(3,4) and gamma(4,4) are both "by an exhaustive
  exact computation"; the appendix derives gamma(4,4) >= 4 from
  gamma(3,4) by restriction and the product bound, with no computation.
- Item 4, upper bounds (3870). VERIFIED.
- Item 4, lower bounds gamma(3,5), gamma(4,5), gamma(3,6) >= 5 (3877 to
  3959). GAP. The lifts are sound (Lemma lem:slice with chi = 4 at the
  base, 129^4 and 257^4 patterns), but the completeness of the base list
  at (3,4) rests on "the projection search of Proposition prop:search run
  at rank 4" (3909 to 3912 for the 16080 minimal four-term decompositions
  of g_2 (x) g_2, and 3926 to 3928 for the second enumeration). No
  rank-4 completeness statement is proved. The remark at 3913 to 3922
  covers only the case in which the three projected terms are linearly
  independent; it does not cover a projected term vanishing, two projected
  terms being parallel, or three nonzero projected terms being dependent,
  and in those cases the rank-3 machinery (Two, the fibers, Lemma
  lem:param with one parameter) does not apply as written. Both
  enumerations depend on it, so their agreement does not close the gap.
  Fill: state and prove a rank-4 analogue of Proposition prop:search with
  the full case analysis, or enumerate the minimal four-term
  decompositions of g_2 (x) g_2 by a route that avoids it (for instance
  slicing to the three-qubit target g_2 (x) g_1 of rank 2, enumerating its
  covers with up to four terms over S_3, and lifting with 33 options per
  term). The scan claim at 3907 (no other stabilizer state in the span of
  either optimal triple) is confirmed by my computation. UNCLEAR (3895):
  the group S_3 x S_4 acts on g_2 (x) g_3 through U (S_3 x S_4) U^dagger,
  not as qubit permutations.
- Lemma lem:fiber (3646). VERIFIED. Both inclusions checked, including
  t != 0 from <w, Pw> = 0 and the index-2 subgroup argument.
- Lemma lem:two (3681). VERIFIED.
- Lemma lem:param (3718). VERIFIED. UNCLEAR: under the hypothesis that u
  is not proportional to d the second alternative is vacuous (in that
  branch u and d are both proportional to the same phased indicator, and
  |S| = 1 is impossible), so the test "or for one number outside it" in
  step (iii) of Proposition prop:search (3767 to 3768) is never needed;
  say so or drop it.
- Proposition prop:search (3750). VERIFIED. The three cases (Pi t_2 = 0,
  independent projections, parallel projections) are exhaustive for two
  remaining terms; alpha, a', b' satisfy Pi a' = Pi b' = v, alpha not in
  {0,1}, and u not proportional to d because chi(psi) > 2.

## Appendix G (lines 3960 to 4178)

- Theorem thm:rank4 (3977) and its statement in Theorem thm:d72. Statement
  matches. The paper's own TODO (3980 to 3983) says the H3 stage and the
  whole exclusion are being re-run; until those records exist the
  certificate described near the end of part (5) is not available.
- Part (1) (3991). VERIFIED. Uses only Proposition prop:exact(d) and
  Lemma lem:slice; the slice of c_4 s_4 at x_1 = 1 must be a stabilizer
  state; 257^3 = 16974593.
- Part (2) (4010). VERIFIED. Slices delta_{4,2-|y|} checked; the slice
  relation s_{y+tau} = mu (-1)^{<z,y>} P s_y follows from a Lagrangian
  element over tau; the four points of weight >= 2 are not an affine
  plane (their sum is 111), and each point and each of the six pairs has
  a coordinate equal to 1 throughout, so part (1) applies.
- Part (3) (4038). VERIFIED. Order 24 x 8 x 2 = 384; lambda_k and the
  entries of D_g recomputed (for Gamma_4: -1, 1, 1 at |y| = 0, 1, 2); my
  enumeration confirms exactly 355 orbits of J_4 on S_4 and 2295 Pauli
  orbits.
- Part (4) (4053). Coverage by visibility count (2, 3, 4 visible terms) is
  complete, and classes A, B, C exhaust four visible terms, H2 two. Two
  GAPs:
  GAP (4069 to 4077): class B assumes the dependency among four distinct
  slices is one-dimensional. A two-dimensional span would be the span of
  a two-term cover of delta_{4,2} containing four pairwise non-parallel
  stabilizer states. My scan of S_4 finds at most 3 stabilizer states in
  each of the six such spans (3 in the span of {u_{4,0}, v_{4,0},
  |0^4> + |1^4>}, 2 in each of the other three spans), so the assumption
  holds, but the paper should state and justify it.
  GAP (4089): class H3 is one line. Three visible slices may be dependent
  ({u_{4,0}, v_{4,0}, |0^4> + |1^4>} is a dependent three-term cover with
  a one-parameter family of coefficients) or contain a repeated slice
  (merging to a two-term cover with a free parameter). The prose does not
  say that these are in the 3330 items, nor how their coefficient
  families are carried into part (5). This is needed for the claim that
  every four-term decomposition has an item in the list.
  UNCLEAR (4078 to 4088): say explicitly that class C is the case of four
  visible terms.
- Part (5) (4096). The slice-equation reduction is sound for covers with
  determined coefficients, and the separate treatment of canceling hidden
  pairs (orthogonal expansion in the 16 Pauli translates, a necessary
  condition checked for all 2295 Pauli orbits) is sound. Three GAPs:
  GAP (4132 to 4136): the modular nonzero test is argued safe only "for
  the covers with determined coefficients". Classes B and C (and the
  degenerate H3 covers) carry free parameters; nothing is said about how
  the parameter is solved for modulo 65521 or why no solution is lost
  there.
  GAP (4137 to 4143): the parallel classification by three random linear
  functionals makes the exclusion probabilistic (a non-parallel state
  misclassified as parallel loses a solution). The theorem is stated
  unconditionally. Fill: compare the 16-entry reductions exactly, which is
  trivial in cost, or state the failure bound in the theorem.
  GAP (4144 to 4152): the floating-point filter can reject candidates and
  is justified by a measured margin, which the paper itself says is "not
  by exactness". Fill: decide every modular candidate exactly (the
  survivors are already decided modulo 2013265921 and over Z[i]), or state
  the dependence in Theorem thm:rank4.
  UNCLEAR (4104): "determined up to sign" holds given the data at the
  coordinate points including z_tau; one clause. UNCLEAR (4113 to 4114,
  4148): "pair kernel" and "census" are not defined.
- Closing paragraph (4172 to 4175). VERIFIED, consistent.

## Computation note

- g_2 (x) g_2 has exactly 2 three-term decompositions (full enumeration
  over S_4 by the residue method, orbit-reduced under the order-8 qubit
  symmetry and closed back, each candidate solved exactly over Q(i)):
  coefficients (1/2, 1/2, -1) and (1/2, 1/2, +1), the two forms of
  Equation (block33) transported by U_3 (x) U_3, as the paper states. No
  other stabilizer state lies in the span of either triple.
- Two-term decompositions: w_3 has 6, w_4 has 15, d_{4,2} has 6.
- The order-384 group has 355 orbits on S_4; 36720/16 = 2295 Pauli orbits.
- Spans of the six two-term covers of delta_{4,2}: three covers share one
  span containing 3 stabilizer states; the other three spans contain only
  their 2.

## Summary

| Tag | Count |
|---|---|
| VERIFIED | 31 |
| ERROR | 0 |
| GAP | 6 |
| MISMATCH | 1 |
| UNCLEAR | 12 |

The six GAPs: rank-4 search completeness behind the (3,4) list (hence
gamma(3,5), gamma(4,5), gamma(3,6) >= 5); class B one-dimensional
dependency (closed by my scan, needs a sentence); class H3 content;
modular test for free-parameter covers; probabilistic parallel test;
floating-point filter. None affects Appendix D, the witnesses, Lemma
lem:slice, Proposition prop:exact, chi(d_{7,2}) >= 4, or Theorems
thm:tile16, thm:sandwich, thm:wproduct items 1 to 3.
