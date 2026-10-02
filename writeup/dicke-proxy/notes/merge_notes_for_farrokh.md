# Merge notes: the Dicke draft of 12 September and the outline of 25 September

Private, embargoed with the rest of `research/private_dicke/`. Written
2026-09-25 alongside the merged first draft `main.tex`. Statement numbers
refer to the 12 September draft (62 pages); labels in backticks refer to the
merged paper.

## What we found in the draft

Every statement of Sections 3, 4, and 6 was read with its proof, and the
identities were re-checked in exact arithmetic (`merge_checks/checks.py`,
`merge_checks/fidelity.py`, `merge_checks/asym.py`, and the new
`merge_checks/tiles.py`). The mathematics of those sections holds up with
the corrections below.

### Incorrect or gapped statements

Proposition 4.5 (page 16). All three clauses are false as stated. The proof
asserts that the residue class of k modulo 4 within {0, ..., n} is {k}
whenever n is at most k + 3; that fails for k at least 4, since k - 4 is
then an interior weight. Counterexamples from the exact table: D(7,4) has
class {0, 4} and chi(D(7,4)) = chi(D(7,3)) = 3, not 2; the clause "k at
most 3" fails at D(6,2) (chi = 3) and at D(7,2), D(8,2), D(8,3) (chi at
least 4); the clause "chi at most 4 whenever n at most k + 7" would settle
chi(D(7,2)) = chi(D(8,2)) = chi(D(8,3)) = 4, and its proof needs
chi(D(n,k+4)) at most 2, which for D(7,2) is chi(W_7) = 4 and for D(8,2) is
chi(D(8,2)) itself. The correct statement is `cor:span`: D(n,k) lies in the
span of the symmetric stabilizer states if and only if every other weight
in its residue class modulo 4 is an endpoint, with chi = 2 when k is alone
in its class and chi at most 3 otherwise. The paragraph after 4.5 is right
about the six values it lists, because in those cells the class is {k} or
{k, n}.

Theorem 4.7 (page 16), displayed constants. The parity-subcube lower bound
max_m C(m,k)^2 2^(1-m) has exponent c_0 k + o(k) with c_0 = 2 log2(2 +
sqrt 2) - 1 = 2.5431, attained at m = (2 + sqrt 2) k, not 3.05 k; the
draft's own Remark 4.11 uses 2.54. The echelon upper bound max_d 2^(-d)
(2^k sum_{j <= k} C(d,j))^2 has exponent (c_0 + 2) k + o(k) = 4.5431 k, not
5.1 k, and the maximizing d is about 3.41 k, not 2k / ln 2. The proof of the
upper bound is correct. The merged `thm:fidelity` carries the corrected
constants with the closed forms.

Proposition 4.17 (page 20), the clause c*_k at most 2 / C(k+3, 3). It rests
on Proposition 4.5 and fails for k at least 4 (chi(D(7,3)) = 3 gives 3/35,
not 2/35; Remark 4.22 repeats the 2/35). Removed. The existence of the
limit and the asymptotic clause survive in `prop:layer-constant`, with the
exponent recomputed from the verified c_sym at most 1/2: c*_k at most
2^(-1.271 k + o(k)) unconditionally, and 2^(-1.477 k + o(k)) if S(13) at
most 54 is confirmed.

Lemma 6.5 (page 38), the hull-dimension formula. The stated formula d =
sum_i d_i + (c - 1) over components is wrong when two or more components are
non-bipartite: for two disjoint triangles it predicts 5, the hull has
dimension 4. The correct formula is d = sum_i (v_i - 1) - [every component
is bipartite] (`lem:hull`, checked against all graphs on at most 6
vertices). The bound v at most d + c + 1 that the draft uses downstream
survives, so Theorem 6.7 and Proposition 4.9 are unaffected once their
proofs use the corrected lemma. The draft's proof was a sketch ("a direct
computation"); the merged paper gives a full proof via the parity of the
cycle space.

Theorem 6.7 (page 39), two gaps in the proof. First, the reduction of a
common-support rank-2 tile to a level set of an F2-quadratic form is
asserted in one sentence; it needs an argument, and the merged paper
supplies one (`lem:level-set`): the case in which the Z4-difference of the
two phases takes three values is excluded by showing that the zero set is
then an affine hyperplane, so the tile has rank 1. Second, the case
analysis assumes that Q is constant on the cosets of the radical of its
polar form. When Q - Q(0) is a nonzero linear functional on the radical,
the level set is a union of 2^(2h) cosets of a hyperplane of the radical and
has exactly 2^(d-1) points; this case is not in the draft and needs its own
bound (it gives at most 8 edges, so the conclusion stands). Both are fixed
in `thm:rank2tile`.

Proposition 6.8 (page 39), the exhaustive step. The draft excludes the
cases |B| in {1, 2} by an enumeration of 3-flats on at most 8 vertices with
no artifact. The enumeration is unnecessary: by the corrected hull lemma, a
3-flat with at least six weight-two points is the hull of K_4 or of K_{2,3},
whose two non-edge points are {0, 1_U} and two weight-four strings
respectively, and two distinct such hulls cannot share their non-edge pair.
Proposition 6.8 is therefore a theorem with a complete proof in the merged
paper (folded into `thm:rank2tile`). The vertex bound "eight suffice" in
the draft was also unjustified as stated (the two flats need not share
vertices); the merged argument does not need it.

Fact 6.3 (page 38). The one-line justification (chi at least ceil(Delta/2))
gives eff at most 6 for a 6-vertex graph with 12 edges, not the claimed 5;
the conclusion "eff above 5 needs 7 vertices" needs Theorem 6.7 and
Proposition 6.8 (a tile of efficiency above 5 has rank at least 3, hence at
least 16 edges). Fixed in `lem:degree`.

Corollary 3.7(iii) and the introduction quote S(m) = Omega~(m^2) from
Mehraban and Tahmasbi; the merged paper writes the bound as Omega(m^2 /
log^2 m), which is what the cited results give.

Remark 4.11 asserts F(D(n, n/2)) = Theta(n^(-1/2)) "exactly up to the
constant by Lemma 4.6". Lemma 4.6 gives only the lower bound (the parity
class); the matching upper bound on the fidelity of the middle layer is
not proved anywhere in the draft and would need an anticoncentration
statement for affine subspaces. The merged `rem:middle` keeps only what is
proved: the lower bound, which is what makes the fidelity certificate weak
there, and the corrected constant 0.2284 at alpha = 0.1464 for the largest
bound the fidelity route can give.

Proposition 7.6 (page 46), the consequence for D(n,2). The statement that a
term of a two-point decomposition is killed only if its difference vector
lies in the X-part of the code is false for general stabilizer codes: a
Z-type element with odd inner product against both points kills the term.
The consequence holds only for X-type codes and for decompositions whose
terms have distinct weight-two difference vectors, a small class. Section 7
goes to the separate paper in any case; the merged paper's Section 9 keeps
the efficiency principle and the exponent formula and omits 7.6.

Theorem 5.9 (page 27). Correct, but the half-page proof is unnecessary:
disjoint supports make the terms orthonormal, and then the capture is the
sum of the overlaps, at most M F, for every target, flat or not. The merged
`prop:orthogonal` states it in that generality with a three-line proof.

### Missing artifacts

Four computer-verified claims have no data in the draft and become red
placeholder notes in the merged paper:

1. Proposition 3.11, S(13) at most 54, and the Table 1 entries for m from 7
   to 14. No vector lists. Every exponent depending on 0.44269 reverts to
   1/2 until the lists are re-verified exactly.
2. Proposition 3.12, S(10) at most 24 and S(12) at most 45. No vector lists;
   the described m = 12 check is least squares with residual 5.9e-13 on "63
   vectors" for a 45-term claim, which contradicts the Table 1 caption.
3. Remark 6.17, gamma(3,3) = 3, gamma(3,4) = 4, gamma(4,4) = 4. The upper
   bounds are identities (checked); the lower bounds cite a bound
   gamma(a,b) at least floor((a-1)/2) + floor((b-1)/2) + 1 attributed to
   the W paper, which is not in its September 21 text, and searches over
   the six- and seven-qubit dictionaries with no records.
4. Proposition 6.9, M_3(2) = 20 for v at most 9. No record.

Also without artifact and dropped: Remark 3.14 (two rank-3 exclusions on
seven qubits), Remark 5.27 (the rigid three-dimensional subspace behind
Proposition 5.26, never written down), and the certified rank-4 search for
D(8,3) of Remark 4.22, which is mentioned only as a heuristic.

Re-verified exactly on our side: the 18 symmetric six-qubit stabilizer
states and dim V_6 = 6; the S(6) = 8 identity u_A + u_B = 2(D(6,1) -
D(6,5)); the 16-edge tile identity; the 36-edge tile identity; the W_3 (x)
W_3 identity; every fidelity value of the Section 5.7 table and rho_2 =
225/32 at n = 6, 7, 8, by exhaustive enumeration of affine subspaces for n
at most 8 (`merge_checks/fidelity.py`); the corrected exponents; the hull
lemma for all graphs on at most 6 vertices; the level-set lemma for d at
most 4; and the classification of 3-flats with at least six weight-two
points.

### Unresolved citations

Six citations to the W paper ([15]) do not resolve against its September
21 text: Lemma 2.1 cites "[15, Lemma 3.4]" (it is Lemma 3.5 there);
Proposition 5.4 and Remark 5.24 cite "[15, Remark 6.4(ii)]" for Xi(r) at
least (r/2)^1.263 (no such remark); Remark 6.17 and Problem 8.1 cite a
lower bound gamma(a,b) at least floor((a-1)/2) + floor((b-1)/2) + 1 (not
there); Section 5.2 attributes a three-qubit state with F = 5/12 and chi = 2
to [15] (not there); Remark 7.4 and Problem 8.7 restate "[15, Problem
8.3]" (the W paper has Problems 8.1 and 8.2 only). The merged paper cites
the W paper descriptively (the W theorem, its weighted form, the fidelity
and extent of W_n, the pairing decomposition, the projection-separation
lemma) and never by number, and the gamma lower bound is in the placeholder
list.

### Internal inconsistencies

Section titles 5.3, 5.4, and 5.7 say "Conjecture H"; the body defines only
Conjecture 1.1. Theorem 3.13 is stated for n divisible by 10 in Section 1.1
and by 13 in the body. The Table 1 caption says "exact rational arithmetic
for m at most 13" against the least-squares description of the m = 12
certificate. The sentence after Corollary 4.3 says chi(D(8,3)) = 4 would
improve the record for c* to 2/21, but 2/21 exceeds the record 3/32, as
Remark 6.13 says. Problem 8.2 asks "is chi(W_4 (x) W_4) = 3?" against
Remark 6.17's gamma(4,4) = 4, and says "at least 6 vertices" against Fact
6.3's 7. Remark 4.22 quotes 2/35 from the wrong clause of Proposition 4.17.

## What the merge did

The merged paper has eleven sections and one appendix,
following the structure of `MERGE_PLAN.md` (50 pages compiled). Every statement outside the
four placeholders carries a complete proof.

### From the draft, surviving as theorems or propositions

Section 3 (spanning number), entire: Proposition 3.3 (`prop:submult`),
Theorem 3.4 (`thm:spanning`), Corollary 3.5 (`cor:symmax`), Theorem 3.6
(`thm:generic`), Corollary 3.7 (`cor:magic`), Remark 3.8
(`rem:texceptional`), Lemma 3.9 and Proposition 3.10 (`prop:s6`, with our
structure lemma replacing the computer-verified footnote and giving S(m) =
m + 1 for m at most 5 as well), Corollary 3.16 (`cor:rigidity`), Remark
3.17 (`rem:scope`).

Section 4: Theorem 4.1 (`thm:linear`), Lemma 4.2 (`lem:link`), Corollary
4.3 (`cor:pascal`, merged with ours), Lemma 4.4 (our `prop:sym`, same two
states), Lemma 4.6 (`lem:flat-fidelity`), Theorem 4.7 (`thm:fidelity`,
constants fixed), Propositions 4.8 and 4.9 (`prop:rho1`, `prop:rho2`),
Corollary 4.10 (`cor:fr`), Remarks 4.11 and 4.12 (`rem:middle`,
`rem:higher-layers`, corrected), Lemma 4.13 (`lem:matching`), Theorem 4.14
(`thm:top-layer`), Corollary 4.15 (`cor:ball`), Problem 4.16
(`prob:all-layer`), Proposition 4.17 (`prop:layer-constant`, numerical
clause fixed), Proposition 4.18 (folded into `prop:layer-constant`), Lemma
4.19 (`lem:flat-in-layer`), Proposition 4.20 (`prop:supermult`), Theorem
4.21 (`thm:layer-records`), Remark 4.22 (`rem:small-tiles`, with M_3(2) =
20 downgraded to a lower bound), Theorem 4.23 (`thm:rational`), Corollary
4.24 (`cor:generic-weights`), Proposition 4.26 (`prop:sfc`, with the
cover-free property spelled out).

Section 6, entire: Theorem 6.2 (`thm:tiling`), Fact 6.3 (`lem:degree`,
fixed), Proposition 6.4 (case of `lem:flat-in-layer`), Lemma 6.5
(`lem:hull`, fixed), Lemma 6.6 (`lem:box-unique`), Theorem 6.7 and
Proposition 6.8 (`thm:rank2tile`, one theorem with a complete proof),
Theorem 6.11 (`thm:tile16`), Proposition 6.12 (`prop:merge`), Remark 6.13
(prose after `prop:merge`), Proposition 6.14 (`prop:bipartite`), Conjecture
6.15 (`conj:c*`), Proposition 6.16 (`prop:sandwich`), Proposition 6.18
(`prop:joint-invariance`).

From Sections 5 and 7, only what the plan listed: Theorem 5.1
(`prop:capture`), Theorem 5.9 in its orthonormal generality
(`prop:orthogonal`), Theorem 5.22 (`prop:gram`), Theorem 7.1
(`prop:efficiency`), Theorem 7.5 (`prop:exponent`, stated as a recursion
with explicit hypotheses), Propositions 7.35 to 7.38 (`lem:teleportation`,
`prop:transfer`, `prop:tcount`, `cor:transfer`; the teleportation lemma
now has a proof, the averaging over measurement outcomes that makes the
approximate rank survive the postselection).

### Moved to the placeholder list

Propositions 3.11 and 3.12 with Table 1 for m at least 7, hence Theorem
3.13; Remark 6.17's values; Proposition 6.9. Each placeholder says what
artifact settles it.

### Moved out, for the separate paper

All of Section 5 except 5.1, 5.9, and 5.22 (the capture estimates,
dimension-coverage, the conditioning bounds, straightening, Lambda+, the
rigid subspaces, Proposition 5.30, Conjecture 5.31, Problem 5.32); all of
Section 7 except 7.1, 7.5, and 7.35 to 7.38 (coordinate deletion, the
2-design cap, the moving-frame cap, the F2 shadow, the description-length
barrier, the norm exponent, the moment and local-invariant barriers, the
polynomial certificate degree, the analysis of the counting method); Problem
8.7. Of these, Propositions 5.23 and 5.26 need the non-orthogonality
hypothesis under which rigid subspaces tensorize stated and proved, 5.26
needs the rigid 3-space written down, 5.29 needs a proof or demotion to a
conjecture, 7.14 needs a proof, and 7.6 needs the X-type and
distinct-difference hypotheses made explicit.

### Removed

Proposition 4.5 (replaced by `cor:span`); the 2 / C(k+3,3) clause of 4.17;
the 2/21 sentence after 4.3; the two withdrawn planned theorems of the
outline (a closed form for chi(D(n,2)) and chi(D(2m,m)) = 2^o(m)), whose
targets are now known to be equivalent to refuting the fidelity-rank and
magic-state conjectures respectively (`cor:fr`, `cor:magic`); and the
planned-results section as a whole, replaced by the open problems.

### Notation changes

One symbol per object, stated in Section 2.5 of the merged paper: the Dicke
state is the unit vector d_{n,k} and its unnormalized indicator
delta_{n,k} (the draft's D^n_k was the indicator); the W state is w_n; the
layer is Lambda_{n,k}; the spanning number is S(U) and S(m) as in the
draft; the fidelity F, the extent xi, and the approximate rank chi_delta
keep the draft's definitions; the edge-set indicator of a hypergraph is
written 1_{E(H)} rather than Psi_H, so that capital Greek letters are not
used for vectors; the radius-k ball is B_{n,k} and its top layer supp_k(psi)
rather than H_k(psi); point masses are kets rather than delta_x, since
delta is used for the Dicke indicators; the constant c_0 = 2 log2(2 + sqrt
2) - 1 names the parity-subcube exponent. The W paper's projection-
separation lemma is stated only for the computational Lagrangian
(`lem:projsep`), which is the only case used.

### Style pass

Following the register of the draft and of arXiv:2605.28586: no Lean names,
artifact paths, hashes, stage names, or timings in the body, the theorem
statements, or the table cells; the verification story is in Section 11
with three tables (statement to certificate, exact computations with times
and hashes, Lean modules), plus one closing line per appendix decomposition
naming its Lean module. The lower-bound column of the exact table cites
`thm:linear` in every cell it covers; the exact computations are presented
as uniqueness results plus the (7,2) exclusion. The abstract and
introduction were rewritten for the merged paper. Citations to the W paper
are descriptive; no numbered internal results of other papers are cited;
no author names are prepended to citations. Every symbol is defined at or
before first use; no display carries prose; no em dashes; US spelling.

### Added on our side during the merge

The proposition xi(D(6,3)) = 1/F(D(6,3)) = 8/5 (`prop:extent`, from the
draft's Lemma 4.6 and our rank-2 decomposition, with F(D(6,3)) = 5/8 from
the exact enumeration); the exact fidelity table for n at most 8
(`prop:small-fidelities`, `tab:fidelity`) as a library stage; the
corrected hull lemma and the level-set lemma with their brute-force checks
(`merge_checks/tiles.py`); the complete proof of the rank-2 tile theorem
without the exhaustive step; the proof of the teleportation lemma for the
approximate rank; new bibliography entries (Mehraban and Tahmasbi, Gosset,
Kothari, and Wu, Roedl, Frankl and Roedl, Wilson, Keevash, Glock, Kuehn,
Lo, and Osthus, Kautz and Singleton, Baertschi and Eidenbenz, Ross and
Selinger, Gottesman and Chuang), each marked "verify" in `refs.bib` where
a field was taken from a reference list rather than the source.

### Not done

Lean witness modules for the four identities of Section 8 (the S(6)
spanning identity and the three tile identities): their targets are not
single Dicke vectors and the generator's Dicke branch does not cover them.
The rank-4 exclusion for D(7,2) (the pod job). The exact re-verification of
the spanning sets, which needs the vector lists. The W_a (x) W_b searches.
Field-by-field verification of the new bibliography entries against the
arXiv or journal pages.
