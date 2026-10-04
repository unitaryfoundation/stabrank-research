# Rank-5 exclusion at D(7,2): design

Private, joint work with Farrokh Labib, embargoed. Written 2026-10-01 on
the private-dicke branch. Sources: NOTES.md sections 5 to 8 (the rank-4
pipeline and its run), the costing note `genesis/dicke/proofs/rank5_costing.md`,
and the vetted notes `05b_d72_exclusion.tex` (slice structure, item classes,
certificate policy) and `08f_filtration.tex` (depth and pair theorems),
cited below as 05b and 08f. Every number marked "estimate" is one.

Goal: settle chi(D(7,2)) in {5, 6}. The rank-6 witness exists (NOTES 2),
chi >= 5 is certified (NOTES 8.11, 05b), so a complete rank-5 search that
finds nothing gives chi(D(7,2)) = 6, and with slicing chi(D(8,3)) = 6 and
chi(D(8,2)) = 6 (NOTES 8.13); a hit gives a new decomposition. This
document is the design of that search, the status of its first kernel, and
the plan for the rest. It claims no exclusion.

## 1. Setting and what carries over from rank 4

A rank-5 decomposition delta_{7,2} = sum_{j<=5} c_j s_j is minimal (chi >= 5),
so its terms are linearly independent and primitive (entries 0, +-1, +-i)
after absorbing units, and its coefficients lie in Q(i) and are nonzero
(08f, normal form). Slice along S = {1, 2, 3} at the base point 000 as in
05b: the slice target at y in F_2^3 is delta_{4, 2 - |y|} (D(4,2) at 000,
W_4 at weight 1, |0000> at weight 2, zero at 111). The slice structure
lemma (05b, Lemma multislice) holds for every term: the set F_j of points
where s_j is visible is an affine flat of F_2^3, the slices on F_j are
phased Pauli translates of one another with one sign character per
direction, and each slice lies in the dictionary L_4 (36,720 states) up to
a scalar. The symmetry lemma (05b, Lemma basesym; the group G of order 384
on the four remaining qubits with its diagonal Clifford correction) carries
rank-5 decompositions to rank-5 decompositions and acts on the base cover,
so one base cover per G-orbit suffices. Permutations of the three sliced
qubits are symmetries too and fix 000 and every base cover; they permute
the points of weight 1 and of weight 2, which the matchers use to reduce
presence patterns (NOTES 7.1).

Let V = {j : 000 in F_j} be the visible terms and v = |V|. Their base
slices form a full v-cover of delta_{4,2} (a multiset of dictionary states
whose combination with the base coefficients is the target, every
coefficient nonzero), so v >= 2 since chi(D(4,2)) = 2, and v <= 5. The
5 - v hidden terms have flats missing 000.

What does not carry over: stage 0. At rank 4 (05b, Lemma stage0) a term
supported in a hyperplane {x_q = 1} left three visible terms on the slice
x_q = 0, the unique minimal decomposition of delta_{6,2}, and one residual
to test. At rank 5 the same slice sees four terms (a 4-term decomposition
of D(6,2), whose enumeration over the 3.2e8 six-qubit states is the
infeasible route (a) of NOTES 5.1) or three terms plus two residual
terms on x_q = 1 (a rank-2 search over the six-qubit dictionary per
residual, 1.7e7 residuals: infeasible). Stage 0 is therefore dropped.
Its consequences at rank 4 were (i) Lemma hidden of 05b (a hidden term is
first visible at a point of weight 1) and (ii) the special cases closed in
the cancelling-pair analysis of NOTES 6.3. Neither is needed for
completeness: the hidden matcher births a term at the first processed
point where the residual shows it, whatever that point is (NOTES 6.1:
"Lemma 5.3's weight-1 first appearance is not imposed and is checked on
the hits"), and the two-pass matcher enumerates all 35 affine flats
missing 000 (NOTES 7.1), including the four planes {x_q = 1} and the
lines and points inside them. The hit check "first visible at weight 1"
must be removed from the rank-5 confirmation, and the weight-2 and 111
births cost more presence patterns (bounded by the 35 flats per hidden
term). The point 111, whose slice target is zero, can now host a hidden
point term only in a cancelling configuration; the matchers already solve
the zero equation there.

## 2. Item classes at five terms

The base cover is a multiset of v states with nonzero merged coefficient
on every state having one copy, plus possibly cancelling groups (several
copies of one state whose coefficients sum to zero at 000). Writing m for
the number of distinct states with nonzero merged coefficient, the merged
equation is a full m-cover of delta_{4,2}, so m in {2, 3, 4, 5}, and a
cancelling group has at least two copies. With five terms:

| v | base at 000 | class | hidden | matcher (existing / new) |
|---|---|---|---|---|
| 5 | five distinct states, independent | A | 0 | slice matcher, no family (existing, Python; compiled n2 = 4 wanted) |
| 5 | five distinct states, rank 4 (kappa = 1) or rank 3 (kappa = 2) | B | 0 | slice matcher with family (kappa = 2 new); compiled one-parameter dense solve (new) |
| 5 | a repeat with nonzero merged coefficients: (2,1,1,1), (2,2,1), (3,1,1), (3,2), (4,1) | C | 0 | slice matcher with blocks (existing) |
| 5 | cancelling pair plus a full 3-term remainder: T_3 + (b,b), (a,a,c) + (b,b) | C | 0 | blocks, hidden fallback (existing) |
| 5 | cancelling triple over a 2-cover: T_2 + (b,b,b) | C | 0 | blocks with a two-parameter split (new) |
| 4 | independent 4-covers (626,041), dependent (14,109), repeated (2,1,1) (11,635 + the (3,1) 12 + (2,2) 6), cancelling T_2 + (b,b) (1,681 orbit representatives) | H4 | 1 | hidden matcher, two-pass matcher (existing); compiled one-hidden-birth matcher (new) |
| 3 | independent 3-covers (3,317), the dependent one, (a,a,b) (12) | H3 | 2 | hidden matcher pair kernel (existing); two births with a family parameter (new) |
| 2 | the six 2-covers | H2 | 3 | three hidden terms (new) |

Multiplicity patterns excluded: (5) and (4) with all ratios equal would
make the target a multiple of one state or zero; a cancelling group next
to four distinct states needs six terms; m = 1 contradicts chi(D(4,2)) = 2.
The H4 base list is exactly the item list of the rank-4 run (all five
stages' bases with v = 4), each now with one hidden term; the H3 bases
are the rank-4 H3 bases with two hidden terms; H2 the six pairs with
three.

### 2.1 Class A: independent full 5-covers (the census)

Enumerated by the kernel of section 4, one cover per G-orbit through the
pivot/partner scheme: the pivot is the smallest orbit representative in
the cover (members in orbits at or above it), the partner the least
non-pivot member reduced to the first representative of its orbit under
the stabilizer of the pivot (NOTES 5.2, step_l_census.py). Completeness
of the scheme is the argument of 05b for size 4, unchanged: for a cover
containing the pivot i, the images under Stab(i) have a least non-pivot
member, minimal over the images, which is the first representative of its
Stab(i)-orbit, and the other three members lie above it. Each cover is
found exactly once (the partner is the least non-pivot member, the third
member the least of the remaining three), which the driver checks.

### 2.2 Class B: dependent 5-covers of distinct states (completeness count)

Let k be a dependency of the five states and r_i = c_i / k_i the ratios on
its support; c + t k is a decomposition for every t, and t = -r_j kills
exactly the states with ratio r_j (05b, class B). Cases by the ratio
pattern on the support of k:

* A singleton ratio r_j: killing j leaves four states with nonzero
  coefficients whose span contains the target, a full 4-cover, independent
  (route R1: the 626,041 covers of the rank-4 census plus a state of their
  span) or dependent (route R1': the 14,109 dependent 4-covers of the
  rank-4 list plus a state of their span). Patterns (4,1), (3,1,1),
  (2,1,1,1), (2,2,1), (3,1), (2,1,1), (2,1) all have a singleton.
* Pattern (2,2) on a 4-point support, or (3,2) on the whole support
  (kill the pair): the remaining three states have nonzero coefficients
  and span the target, a full 3-cover (independent or the one dependent
  one), and the killed pair is parallel modulo its span (route R2: the
  residue kernel of `dependent_covers`, as at rank 4).
* Pattern (3) on a 3-point support: sum over the triple of k_i u_i = 0,
  a linear dependency among three dictionary states (a parallel triple:
  b, Pb, P'b type relations exist, |0> is proportional to |+> + |->), and
  the remaining two states form a full 2-cover (route R3: the six 2-covers
  plus every dependent triple of distinct dictionary states outside their
  span, with the fullness check). This route is new at rank 5 (NOTES
  8.12): at rank 4 the complement of a 3-point support was one state.
  The dependent triples are enumerated once by a residue kernel over the
  dictionary (reduce modulo each state a, group the parallel classes),
  O(N^2) in compiled code.
* Pattern (5), (4), and (2) are impossible: all ratios equal makes the
  target a combination of the states outside the support (none, one, or
  three states; the last is pattern (2) on a 2-point support, which would
  make two distinct dictionary states parallel).

Every dependent 5-cover of distinct states therefore comes from R1, R1',
R2, or R3, and the lists are generated from the rank-4 census and lists
plus the parallel triples, then deduplicated. The coefficient family has
kappa = 5 - rank in {1, 2, 3}; rank 2 (five distinct states in the span of
a 2-cover) arrives through R1' from the rank-4 route-three covers and would
need a three-parameter family; the lists will say whether it occurs.

### 2.3 Class C: repeated base states

Merged coefficients nonzero: the distinct states form a full m-cover with
multiplicities summing to 5, generated from the pools T u span(T) for the
3-covers and T_2 u span(T_2) for the 2-covers with the `ok` test of
degenerate_lists.py (a family exists in which no unrepeated state is dead),
patterns (2,1,1,1) over the 4-covers, (2,2,1) and (3,1,1) over the
3-covers, (3,2) and (4,1) over the 2-covers. Cancelling groups: a pair
(b, b) whose coefficients cancel at 000 leaves three terms with nonzero
merged coefficients, a full 3-cover T_3 of distinct states or an (a,a,c)
multiset, with b outside T_3 u span(T_3) (otherwise the pair is a
merged-coefficient item); a cancelling triple (b,b,b) leaves a 2-cover; a
cancelling pair with a 3-term remainder containing a second cancelling
group is impossible (five terms). G acts on the pairs (remainder, b), and
one representative per orbit is enumerated as at rank 4 (NOTES 6.3; the
1,681 of 220,305 pairs there become, estimate, about 3,318 x 36,720 / 384
= 3e5 representatives over the 3-covers). The cancelling triple has a
two-parameter split (c_1 + c_2 + c_3 = 0 at 000), a new block type.

### 2.4 Hidden terms: births, cancelling births, and what the matchers assume

The hidden matcher (NOTES 6.1) treats an unborn hidden term as absent and
births it at the first processed point where the residual (target slice
minus the born terms' contributions) is nonzero: one dictionary state for
one birth, the span of two for two births (including two copies of one
state). This is complete when, at the first processed point of each
hidden term's flat, the hidden contributions do not cancel exactly. Two
hidden terms with parallel slices at a common first point y and
coefficients cancelling there (c_1 s_1(y) + c_2 s_2(y) = 0, so |c_1| =
|c_2| and s_1(y), s_2(y) the same dictionary state up to a unit) leave a
zero residual at y, are treated as absent there, and are born later with
flats built from the later point; a flat that contains y is then
representable only if y's offset lies in the span of later offsets, which
fails for lines through y and for planes containing a cancellation line.
The sum s = c_1 s_1 + c_2 s_2 is nonzero (independence), so a later birth
happens, and the matcher finds any representation of s on the later
points as at most two stabilizer terms in its model; when s restricted to
the later points is itself one or two stabilizer states supported in
flats with a fixed-1 coordinate the alternative decomposition is one that
stage 0 excluded at rank 4, but at rank 5 stage 0 is gone and the general
case (NOTES 6.3: "the argument does not close in general") remains. The
rank-5 design therefore treats cancelling hidden births explicitly:

* Hidden same-support block (costing note, section 3, item 2): two hidden
  terms born jointly at a point y as two copies of one dictionary state b
  with coefficients summing to zero at y (one block with two coefficients,
  the pair kernel restricted to same-support pairs), continued jointly at
  later points by the structure lemma. This is the (b, b) cancelling block
  of stage C moved to a hidden base point. It is needed anyway for the
  depth filter's residual class (section 3, filter F3) and it closes the
  completeness gap above for pairs. The same block at the base point 000
  is the existing stage C cancelling-pair list.
* Three hidden terms (H2) can cancel in pairs or as a triple at a point;
  the triple kernel of the three-hidden route must include the cancelling
  triple (b, b, b) and the pair-plus-one case.

The rank-4 H2 stage (six items, two hidden terms over a 2-cover) ran with
the birth logic above and no same-support block; whether a hidden pair
cancelling at its first point can occur there is not settled by NOTES 6.3,
so the rank-4 certificate should be re-examined on this point (a bounded
job: the six 2-covers with the hidden same-support block, once it exists).
This is flagged, not resolved, here.

The other new matcher classes (NOTES 8.12): two births with a family
parameter (H3 over the dependent 3-cover and the (a,a,b) multisets: the
pencil path handles one birth with one parameter; two births need the
dense path with two wildcard columns), kappa = 2 families in stages B and
C and in the two-pass matcher's skeleton pass (`parameter_values` and
`pin_family` branch one parameter; with two, the pinning groups give a
finite set of pairs plus generic branches), and the equal-modulus
same-support class of NOTES 8.7 in bulk (the costing note shows the depth
survivors are enriched in it: 80 percent have a same-support level-0 pair,
half of those with equal modulus).

## 3. The filters: what the depth and pair theorems remove, soundly

Notation from 08f: pi = 1 + i, v_pi the pi-adic valuation on Q(i) with
v_pi(z) = v_2(N(z)) for the norm N(z) = |z|^2, the depth D = -min_j
v_pi(c_j) of a decomposition, the level sets I_t = {j : v_pi(c_j) = t - D}.

Theorems used (08f): Corollary depth2, "at (7,2) every decomposition with
at most five terms has depth at least 2"; Theorem levels, relation (0):
the supports of the level-0 terms sum to zero over F_2 when D >= 1; Lemma
small: a minimal F_2-dependency of flats has size at least 2, size 2 means
equal flats, size 3 means type (I) (a flat split into two parallel halves)
or type (II) (three double cosets of a codimension-2 subspace); Theorem
pair: with D = 2 and |I_0| = 2 the two level-0 terms share their support
A and r >= 2 + rho_2(delta + 1_{A \ (Q_1 triangle Q_2)}), which for the
pair u_{7,0}, v_{7,0} gives r >= 6 (first kind) and r >= 7 (second kind).

Base coefficients carry the valuations. The base slice of a primitive
term at 000 is a nonzero primitive vector (a restriction), equal to a
dictionary state times a unit, so the base cover's coefficient on that
state is c_j times a unit and has the same valuation. The target slices
are 0/1 vectors. Write D_base = -min over the visible terms of v_pi(c_j),
computed exactly by the census kernel (section 4) from the unique
coefficients of an independent cover.

Per-item filters, each with the statement it rests on:

* F1 (class A). An independent full 5-cover with D_base <= 1 is
  discarded. All five terms are visible, so D = D_base, and Corollary
  depth2 forbids D <= 1. Exact fraction on the late pivots: 50 percent
  survive (costing note); estimate for the census 30 to 60 percent.
* F2 (class H4, independent 4-cover bases). An independent 4-cover base
  with D_base <= 1 is discarded. The hidden term h is alone at its first
  point y: c_h s_h(y) = delta_y - sum over visible j of c_j (s_j)_y, every
  (s_j)_y a unit times a Pauli translate of a primitive state (hence
  primitive) or zero, delta_y integral, so every entry of the right side
  has v_pi >= -D_base, and s_h(y) has an entry of valuation 0, so v_pi(c_h)
  >= -D_base and D = D_base. Estimate: 50 to 70 percent of the 626,041
  independent bases discarded (the two 4-cover samples give 28.7 and 51.0
  percent survivors). The dependent and repeated H4 bases (25,762) carry a
  free parameter at 000 and are not filtered.
* F3 (class H3, independent 3-cover bases). An independent 3-cover base
  with D_base <= 1 cannot carry a rank-5 decomposition unless the two
  hidden terms are born at the same point with equal valuation below
  -D_base and cancelling leading digits; then I_0 is the hidden pair, and
  Lemma small forces equal 7-qubit supports. So the 1,906 bases with
  D_base <= 1 (exact: 3,317 - 1,411) are searched only in the hidden
  same-support class of section 2.4, and the 1,411 with D_base >= 2 in
  full. The same-support search on the restricted items is the block
  matcher, which handles exactly the cancelling configuration; the
  exemption is therefore not a weakening.
* F4 (class H2). One of the six 2-covers has D_base = 2 (the pair
  (u_{4,0}, v_{4,0}) = (1285, 21746)); the other five have D_base = 0 and
  carry a decomposition only if I_0 lies among the three hidden terms:
  a same-support pair or a type (I)/(II) triple (Lemma small), which the
  three-hidden route enumerates in that restricted form.
* F5 (pair veto, all stages). When a skeleton fixes the two level-0 terms
  as the identity lift of the pair (1285, 21746) (both visible at all
  eight points with identity translates, i.e. the 7-qubit pair u_{7,0},
  v_{7,0} up to units), Theorem pair gives r >= 6: the skeleton is
  dropped. Negligible cost and saving; included for completeness of the
  theorem's use. Pauli-twisted lifts and the lifts |0> x u_{6,0} are not
  covered by the theorem and stay.
* F6 (branch filter in B and C, and in the dependent and repeated parts of
  H4). Once a slice solution pins the family parameter(s) so that every
  visible coefficient is determined, D of the pinned coefficients must be
  at least 2 (all five terms visible in B and C; in H4 the hidden term's
  valuation is bounded as in F2 once the visible ones are pinned), and
  branches with D <= 1 are dropped before the joins. Sound by the same
  statements; the saving is unmeasured and does not reduce the dense
  solve itself.

The filters discard only items or branches that the cited statements prove
cannot extend to a rank-5 decomposition. The census records the depth of
every independent full cover found and the count discarded, so the filter
is auditable without storing the discarded covers (3e8 covers, estimate,
would be about 6 GB; the survivors are 1 to 2e8 at most and are stored).

Level-aware option pruning (costing note, item 3) is a further sound
reduction inside the matchers (relation (0) restricted to each point:
the present level-0 terms cover each point evenly) and is left to the
matcher phase.

## 4. The census kernel (phase 1, delivered)

`cpp/src/dicke_census.cpp`, header `cpp/include/stabrank/dicke_census.hpp`,
bound as `stabrank_core.dicke_census_pivot`, `dicke_census_decide`,
`dicke_census_version`; driver `research/private_dicke/census5.py`; tests
`cpp/tests/test_dicke_census.cpp` and `tests/test_dicke_census.py`.

Enumeration. Input: the dictionary reduced modulo the target over F_65521
(the `Q1` of `DickeCoverEnumerator`), the phase codes of the dictionary
(entries 0, +-1, +-i), the integer target, the pivot, its sorted partner
list, and the member mask. For r = 5 and each partner j: the members
above j with a nonzero image R_l modulo span(target, u_i, u_j) are
listed; for each third member k, the residues of the l > k modulo R_k
are compared projectively through functionals: with a fixed random
functional phi with phi(R_k) != 0, the residue is taken as phi(R_k) R_l -
phi(R_l) R_k (a nonzero multiple of the projection along R_k onto ker phi),
and three further random functionals F_t evaluate on it as phi_k F_t[l] -
phi_l F_t[k], so the inner step costs a few multiplications mod 65521 and
no access to the rows. Parallel residues share the zero pattern of (F_1,
F_2, F_3) and the normalized values F_2/F_1, F_3/F_1 (projective
invariants), which form the key of an open-addressing table with stamps
per k; equal keys give the candidate pairs (a, b). Members with phi(R_k) = 0
(one in 65,521) take the leading-coordinate path of cover5.cpp; residues
on which all three functionals vanish are decided on the full vector. For
r = 4 the members above j are grouped by the canonical key of R_l itself;
for r = 3 the members are grouped modulo span(target, u_i) without a
partner loop.

Completeness of the modular pass. If the five states are independent over
Q(i) with the target in their span, then the images of a and b are parallel
modulo span(target, u_i, u_j, u_k) over Q(i), the relation reduces modulo
65521, and no nonzero residue reduces to zero: after t reductions the
entries of a residue are ratios of (t+1) x (t+1) minors to t x t minors of
matrices with entries in {0, +-1, +-i} and a 0/1 column, of norm at most
(t+1)^{t+1} <= 256 for t <= 3, below the prime, so a nonzero minor stays
nonzero mod 65521 and a parallel relation (its ratio is such a ratio of
minors) survives. The hash pass therefore proposes every cover; it may also
propose non-covers (key collisions, or parallel pairs whose five states are
dependent), which the exact decision rejects.

Exact decision. For a candidate set the Gram system G c = h over Z[i]
(G = S^H S, h = S^H psi, S the 16 x r matrix of the states) is solved by
Cramer: det G is a non-negative integer (zero exactly when the states are
dependent), det_j the determinants with column j replaced by h, and the
identity sum_j det_j u_j = det(G) psi is verified in Gaussian integers
(for independent states the normal-equation solution is the least-squares
solution, so the identity holds iff the target is in the span). Then c_j =
det_j / det(G), full iff every det_j != 0, v_pi(c_j) = v_2(N(det_j)) -
2 v_2(det G), depth = max_j(-v_pi(c_j)). Entries of G are bounded by 16 in
modulus, so a 5 x 5 Laplace expansion stays below 1.3e8 and the check below
2^31, inside int64. Dependent sets are decided modulo 2013265921 and 65521
for span and fullness as in cover5.cpp and reported separately (a parallel
pair with five dependent states never spans the target, since the span of
the five states plus the target has dimension exactly 5 in that case, and
the controls found none). Nothing in the decision depends on the hash.

Dependence test on matches. Almost every matching pair is a dependent
5-set (three members dependent modulo span(u_i, u_j): the Pauli-orbit
structure of the dictionary makes such triples abundant), and deciding
each by Cramer dominated the first benchmark. A match is skipped exactly
when the five states are dependent, by the following test. In the
quotient by span(u_i, u_j, u_k) alone, the images res'_a, res'_b of the
pair and the image T'' of the target are coplanar (that is what the match
says, up to a key collision), res'_a = alpha T'' + beta res'_b, and the
set is dependent iff alpha = 0. With two fixed integer functionals psi_1,
psi_2 modulo 2013265921, alpha = cross(res'_a, res'_b) / cross(T'',
res'_b) where cross(x, y) = psi_1(x) psi_2(y) - psi_2(x) psi_1(y). The
numerator of alpha, after clearing denominators, is a minor of order at
most 5 of the 16 x 6 matrix of the five states and the target, of norm at
most 5^5 = 3,125 < 2013265921, so a vanishing numerator modulo the prime
with a nonzero denominator forces alpha = 0 exactly, and no cover is ever
skipped (for a true cover the identity holds over Q(i) and alpha != 0). A
vanishing denominator, a key collision, or phi'(R'_k) = 0 sends the pair
to the exact decision as before. The residues modulo u_k are read through
the functionals as in the hash pass (rows reduced modulo u_i and u_j over
F_2013265921, computed once per partner), so the test costs a few
multiplications per match.

Output. Per cover: sorted indices, the five valuations, depth, flags;
counts of candidates, triples, discarded covers, the depth histogram of
every independent full cover (so the filter is auditable), dependent and
non-spanning candidates, slow paths, overflow residues. `keep_min_depth`
drops independent full covers below the threshold inside the kernel
(counted, not returned). The driver asserts that no cover is listed twice.

Controls (laptop, nice 19; `census5.py D72 control`, 107 s):

| control | kernel | reference |
|---|---|---|
| r = 3, all 355 pivots | 3,317 independent full 3-covers, 75.6 s (Python overhead of the pivot plans) | census_D72_3.json, 3,317; depth histogram {0: 1061, 1: 845, 2: 1168, 3: 226, 4: 17} equal to the costing counts |
| r = 4, pivot 0 | 8,438 covers, 1.0 s, 250,266 candidates | census_D72_4_0_1.json, 8,438 in 24 s of Python with 2.6e6 candidates |
| r = 4, pivot 240 | 86 covers, 3.6 s | 86 |
| r = 4, pivot 340 | 48 covers | 48 |
| r = 4 depth over pivots 0, 1, 240, 340 | {0: 4080, 1: 2036, 2: 2292, 3: 149, 4: 15}, 2,456 survivors of 8,572 | costing counts, equal |
| r = 5, pivot 340 | 1,103 covers, 0.26 s | NOTES 8.12: 1,103 in 30.8 s of Python |
| r = 5, pivots 337 to 354 | 23,072 covers, histogram {1: 11516, 2: 9141, 3: 2206, 4: 201, 5: 8}, 11,556 survivors, 16.6 s | costing counts, equal (240 s of Python) |
| r = 5, pivot 320, filter at depth 2 | 586 survivors, 0 discarded, 9.9 s | costing counts, 586 all of depth 2 |
| valuations of 60 covers | equal to a Fraction-arithmetic reference | |

The Catch2 tests run the kernel against brute force on a synthetic
dictionary of 60 primitive vectors in dimension 8 with a planted depth-2
pair (the quadric indicator (u_+ - u_q)/2) and a planted depth-0 basis
cover, at r = 3, 4, 5 (1, 18, and 492 full independent covers), with the
filter, the member mask, and the partner convention; the pytest file runs
the two-qubit dictionary (60 states, D(2,1) and the weight-at-most-1
indicator) against numpy brute force at r = 3 and 4 with the filter, the
planted depth-2 pair (|++> - |-->)/2 of D(2,1), the stored pivots 240 and
340 at r = 4, pivot 340 at r = 5 with the filter, the Fraction reference,
and the content hash's independence of timings.

Throughput and extrapolation: see section 6.

## 5. Certificate format

As in the rank-4 run (NOTES 6.1, 8.10, 8.11; aggregate.py after 7ed0964),
every record carries a content hash over its decision content only and a
full hash over the whole record; rechecks compare content hashes.

Census files `data/census5_D72_5_<lo>_<hi>[_p<a>_<b>].json`, one per work
unit (a pivot range, or a partner chunk of one pivot; the kernel is
independent across partners, so a chunk is an exact piece of the pivot):
which, target, base, r, pivots, n_pivots_total, partners and
n_partners_total (for chunks), min_depth, N, the sha256 of the dictionary
codes, the survivors with their valuations, the depth histogram of every
independent full cover found, the discarded count, the dependent spanning
sets found (none expected), the dead-coefficient and non-spanning
candidate counts; these fields form `content_sha256`. Timings, per-pivot
statistics, seed, kernel version, and git commit are recorded outside the
content hash. `census5.py D72 merge` checks that the units tile the 355
pivots exactly once (and each split pivot's partner list), that min_depth,
dictionary, kernel, and seed agree, re-verifies every content hash, and
writes `census5_D72_5_merged.json` with the sorted survivors, the summed
histogram and counts, and a content hash over them; `census5.py D72
recheck --recheck K --recheck-seed S` re-runs K units and compares content
hashes. The merged survivor list is the stage-A item list of the
partition; its content hash goes into every batch record as the rank-4
partition hash did.

Batch records keep the rank-4 schema (items, matched, refused, hits with
terms as phase codes and their exact and numeric decisions, undecided list)
with these additions: the filter decisions per item (depth of the base,
filter applied, restricted class for F3/F4), the matcher path, and for
hits the valuations of the full decomposition (a check of Corollary depth2
on every hit). A hit is re-decided from its phase codes mod 2013265921 and
numerically as before; DECOMPOSITION FOUND exits 2 when the target lies in
the span of five independent terms with nonzero coefficients.

Controls before the launch, on the pod: the census controls above, the
rank-4 census reproduced through the kernel at r = 4 over all 355 pivots
(626,041 independent covers, NOTES 8.11; about 2.7e10 inner steps, under
an hour), the planted controls of step_o_planted.py extended to five terms
and to hidden births at weight-2 points, the W_7 controls of NOTES 6.2 and
7.2 unchanged (they exercise the same matchers), and the rank-6 witness of
D(7,2) sliced along three qubits as a positive control of the rank-5
matchers with one term removed (five of its six terms over their base,
the sixth as the residual, should be found by the one-hidden matcher).
Seeded rechecks: three census units and three batches per stage, seed
recorded in the aggregate log, compared on content.

## 6. Throughput and the census extrapolation

Work model (`census5.py D72 work`, `data/pivot_work_D72.json`): the inner
step count of the kernel is, per pivot, the sum over partners of (members
above the partner) squared over two at r = 5 and the sum of members above
the partner at r = 4. Totals over the 355 pivots: 2.73e14 steps at r = 5
and 2.75e10 at r = 4. The five largest pivots (indices 28, 55, 36, 11, 26
in the orbit order) carry 7.2e12, 6.2e12, 4.6e12, 4.5e12, and 4.2e12
steps; the early pivots have 36,700 members and thousands of partner
classes (pivot 4: 10,172).

Measured (laptop, Apple M5 Pro, one process at nice 19, `census5.py D72
bench --pivots 300 303`, r = 5 with the filter at depth 2):

| pivot | members | partners | steps | survivors | discarded | candidates decided | seconds | ns per step |
|---|---|---|---|---|---|---|---|---|
| 300 | 3,777 | 835 | 3.07e9 | 82,361 | 87,812 | 485,528 | 24.7 | 8.1 |
| 301 | 3,729 | 271 | 1.11e9 | 120,461 | 92,627 | 924,343 | 10.7 | 9.6 |
| 302 | 3,717 | 1,040 | 3.70e9 | 4,078 | 1,399 | 99,566 | 26.3 | 7.1 |

7.8 ns per inner step over the three pivots. Before the exact dependence
test of section 4 the same pivots took 38.8 ns per step, with 85 million
candidates on pivot 300 alone (matching pairs whose five states are
dependent: 99.8 percent of all matches), every one decided by the Cramer
path; the test removes them at 20 ns each and leaves the inner loop as the
cost. The three pivots agree with the earlier run on every survivor count.

Extrapolation with the work model: 2.73e14 steps x 7.8 ns = 594 CPU-h on
the laptop for the full census (estimate; the per-step rate is measured on
pivots with 3,700 members, and the early pivots with 36,700 members have
larger tables and member arrays, so expect 600 to 900 CPU-h). The five
largest pivots are 28 (15.6 h), 55 (13.4 h), 36 (10.0 h), 11 (9.8 h), and
26 (9.2 h) at this rate, which is why the pod chain splits a pivot into
partner chunks. On the pod (single-core speed about half the laptop's,
NOTES pod memory) this is 1,200 to 1,800 pod CPU-h, 3.5 to 5 days of wall
time with 14 workers, against the 50 to 500 CPU-h guessed in NOTES 8.12
(whose per-pivot measurement was the late pivot 340, which is 2e-6 of the
work). Survivors: the three pivots keep 48, 57, and 74 percent; the census
total is still 3e7 to 3e8 (estimate), 1 to 2e8 survivors.

A further factor of about 2 in the inner loop is available (one modular
reduction per step can be deferred to match time, and the functional
evaluations vectorize), and the partner loop parallelizes across processes
without communication; neither is needed to start the census.

## 7. Pod plan

The cpu5c pod is gone (2026-10-01); every pod step assumes a fresh
machine. `pod/rank5_pod_setup.sh HOST PORT [KEY]` rsyncs this working tree
(the branch is local-only; .git is excluded and the commit hash written to
GIT_COMMIT), installs uv, gcc-10, cmake, builds the extension with
CC=gcc-10 CXX=g++-10 through `uv sync --reinstall-package stabrank`,
checks the kernel import, and runs the pytest file and the census
controls. `pod/rank5_census_chain.sh` (launched with setsid nohup ... <
/dev/null) measures the pod rate on pivots 300 to 305, cuts the work into
units of TARGET_S seconds with `census5.py D72 ranges` (partner chunks for
the early pivots, so the long pole is one unit, not one pivot), runs them
WORKERS at a time, then merge and recheck; markers C5_START,
C5_RANGES_DONE, C5_CENSUS_DONE, C5_MERGE_EXIT, C5_RECHECK_EXIT,
C5_CHAIN_DONE. Memory per unit is tens of megabytes (the kernel keeps one
reduced copy of the dictionary and the survivors), so 14 workers on 124 GB
are safe; the rank-4 census's 10 GB per job came from numpy's batched SVD,
which the kernel does not use.

## 8. Phase plan for the remaining kernels and matcher classes

Order chosen so that the pod can start the census as early as possible and
the stages that depend on it come next; effort in working days of one
person, estimates.

| phase | what | depends on | effort | note |
|---|---|---|---|---|
| 1 (done) | census kernel with the depth filter, driver, controls, pod scripts | | | this document |
| 2 | pod census: setup, controls, census (section 6), merge, recheck | a pod | 0.5 day of attention; 1,200 to 1,800 pod CPU-h, 3.5 to 5 days of wall time (estimate) | start as soon as a pod exists; nothing else is needed for it |
| 3 | lists at rank 5: routes R1, R1', R2, R3 (parallel triples, compiled residue kernel), repeated multisets, cancelling pairs over 3-covers and (a,a,c), cancelling triples; orbit reduction; hashes; item counts per class measured | the rank-4 census files (re-run through the kernel at r = 4 on the pod, under an hour) | 2 days | runs alongside phase 2 on the pod; the counts decide the matcher budget |
| 4 | compiled one-parameter dense solve for B and C (n2 = 4 slice equations, family kappa = 1, Laplace-feature product of slice_cover._dense in C++), kappa = 2 by branching the second parameter on the pinning groups, the cancelling-triple block, and filter F6 | phase 3 counts | 4 days | the 28,000 CPU-h of B and C with present matchers (estimate) become about 900 (estimate, factor 30 of the H^6 kernel) |
| 5 | compiled one-hidden-birth matcher for H4 (per point: canonical-form lookup of the residual in the dictionary with the options of four visible terms enumerated in the interleaved order, hash on three functionals; the Pauli-related classes through the two-pass matcher as now) with filter F2 | phase 3 | 4 days | 6,000 CPU-h (estimate) to 70 to 100 after the filter and the factor 30 |
| 6 | hidden same-support block (joint birth of a cancelling pair, continuation as one block; also the rank-4 H2 re-examination of section 2.4), two births with a family parameter, three hidden terms with the triple kernel (one full H2 base, five restricted) | phase 5 | 3 days | the H3 and H2 stages: 1,100 CPU-h (estimate) with present rates, less with the block |
| 7 | compiled n2 = 4 slice matcher for stage A (relax slice_match.cpp from n2 <= 3, or reuse the phase-5 kernel with no hidden term) | phase 5 | 1 day | stage A at 0.1 s per item in Python is 250 to 5,000 CPU-h (estimate) on the survivors, 8 to 170 compiled |
| 8 | partition, batch runner, aggregate, certificate at rank 5 (schema of section 5), planted and witness controls, rate measurements on filter survivors | phases 4 to 7 | 2 days | the pod run follows; the survivors are enriched in the Pauli-related and same-support classes, so rates must be re-measured before the batch partition |

Total about 16 working days of implementation after the census starts;
pod time after the census, with every kernel in place, 1,500 to 2,800
CPU-h (costing note, estimate), 4 to 7 days on 16 vCPU. The order puts
the census first because it needs nothing else and runs for days; phase 3
runs concurrently because its lists size every later phase; phases 4 and
5 are the two large kernels and can be built in either order, 4 first
because B and C are the largest cost without a kernel; phases 6 and 7 are
smaller; phase 8 assembles.

## 9. Perlmutter route (2026-10-04): the orbit reduction of classes B and C

Written after the measurement of NOTES 8.15 stopped the campaign at
about 30,000 node-hours, 29,000 of them in class B (70,352,543 dependent
five-covers at 190 s each) and 640 in class C. This section records what
symmetry the lists of lists5.py were reduced by, the larger group that
the sliced problem admits, the exact orbit counts under both, the
soundness argument, the first-point statistics on the representatives,
and the resulting plan. Numbers marked "measured" are from the records in
`results/D72_rank5/orbits/` (orbits5.py) and `results/D72_rank5/measure/`
(measure5.py); the rest are estimates.

### 9.1 What the class-B list was reduced by

Nothing, at the level of five-covers. Route R1 runs over the 626,041
census 4-covers (one per pivot/partner class, a partial G-reduction of
the 4-covers, section 2.1) and adds a state of the span; route R1' over
the 14,109 dependent 4-covers likewise; route R2 over the 3,317 + 1
census 3-covers and the pairs parallel modulo them; route R3 over the SIX
full 2-covers (the complete list, no reduction at all) and all 8.7
million dependent triples. The merge of lists5.py deduplicates sorted
index tuples only. So a five-cover is listed once per sub-cover route
that produces it, and its G-images are listed whenever their own
sub-covers are census representatives. Measured (orbits5.py, the full
orbits of every listed cover): the 70,352,543 listed class-B covers lie
in orbits whose union has 131,539,872 distinct five-covers under G and
the same number under G' below (the two canonicalizations agree on this
total, a check of both); the list holds 53 percent of the class, with
R3 complete (its 52,133,883 covers are 52,133,800 plus 83 orbit members,
that is, every G'-image of an R3 cover is itself in the R3 list, as it
must be since the six 2-covers and the triples are complete lists) and
R1 and R2 at 6 and 33 percent of their orbit unions. The class-C list
(repeated multisets, 2,580,532) is likewise unreduced; its orbit union
has 97,932,654 multisets.

### 9.2 The twisted symmetry group G'

G of 05b (Lemma basesym, order 384: the 24 qubit permutations of R,
S^{(x)4}, K_4, and complex conjugation) consists of the maps g on the
four base qubits such that D_g (x) g is a symmetry of delta_{7,2} with
D_g diagonal on the sliced qubits, so that g acts on every slice. The
sliced problem admits more (symmetry5.py): a Clifford unitary of the
block form

    C = sum_{y in F_2^3} |y><y| (x) lambda_y P^{|y|} g,

with g a Clifford on R, P a Hermitian Pauli on R, and lambda a diagonal
Clifford phase pattern on S (lambda_111 free, the slice there is zero),
is a product of three controlled-Paulis (one per sliced qubit), a
diagonal Clifford on S, and g, hence Clifford, and it fixes delta_{7,2} =
sum_y |y> (x) delta_{4,2-|y|} exactly when g delta_{4,2} = mu_000
delta_{4,2}, P g delta_{4,1} = mu_y delta_{4,1} at the three points of
weight one, g |0000> = mu_y |0000> at the three points of weight two,
and lambda_y = 1/mu_y extends to a diagonal Clifford pattern. Which g
qualify: g fixes |0000> up to phase, so it is a diagonal Clifford times a
linear map x -> Mx of the basis, and it preserves the weight-2 strings up
to phase, which forces M = pi + parity(x) u with pi a qubit permutation
and u of even weight (192 maps) and the diagonal phase i^{l.x}
(-1)^{q(x)} constant on the weight-2 strings (64 patterns); the twist P =
X^u Z^a exists exactly when the phases of g delta_{4,1} on u + W_1 are
real multiples of one another. symmetry5.py enumerates the 12,288 such
g, verifies on a sample (and on every generator used) that the lift C
conjugates the fourteen Pauli generators to Paulis and fixes
delta_{7,2}, and closes the induced permutations of the 36,720-state
dictionary: G' has order 24,576 = 64 x 384 on the dictionary (12,288
maps times conjugation), contains G, and has 146 orbits on the
dictionary against 355 for G. (This is the full group of Clifford
symmetries of delta_{7,2} that preserve the slice decomposition along S
up to permuting the sliced qubits: such a symmetry must map |y> (x) v to
|Ay> (x) U_y v with A a permutation of S, because a Clifford cannot carry
the W-state slice to the stabilizer-state slice, and the U_y are then
Pauli twists of U_000 = g by the Clifford condition on the controlled
structure. The permutations of S themselves fix every base cover.)

Soundness of the orbit reduction. Let C be such a lift of g in G' (or
kappa times one). C maps a decomposition delta_{7,2} = sum_j c_j s_j
with five terms to delta_{7,2} = sum_j c_j' C s_j with five stabilizer
terms (C is Clifford or antiunitary Clifford; c_j' = c_j or its
conjugate), and the slice of C s_j at y is lambda_y P^{|y|} g (s_j)_y, a
nonzero multiple of a Pauli translate of g (s_j)_y. Hence (i) the set
F_j of points where a term is visible is preserved; (ii) the base cover
at 000 of the image decomposition is g applied to the base cover (same
multiset structure: distinct states stay distinct, a dependency stays a
dependency with the same kappa, repeats stay repeats); (iii) the slice
structure lemma (05b, multislice) holds for the image terms with the
Pauli translates composed with P^{|y|}. For class B and class C the item
is the base cover alone (no hidden-flat data), so the item g(T) carries a
rank-5 decomposition iff T does, and the decision of the matcher on an
item, which is the exact enumeration of all decompositions with that
base cover, is the same for T and for g(T) up to the bijection C. The
matcher's objects are all carried along by C: the target delta_{7,2} is
fixed exactly (lambda is chosen so, and the point 111 carries no
equation); the slice targets delta_{4,2-|y|} are fixed up to the scalars
mu_y, which the matcher never sees because it solves each slice equation
over the dictionary up to the scalar of every term (the coefficient
family absorbs it); the dictionary states are permuted (symmetry_perms
checks that g maps the dictionary to itself); the option lists of a term
(its 65 phased Pauli translates) are permuted by conjugation with
P^{|y|} g, and the exact decision of a hit (span, rank, nonzero
coefficients over Z[i] modulo two primes and numerically) is invariant
under the unitary C and under conjugation. Every element type is
covered by the one argument: the untwisted elements (G itself, P = I),
the twisted ones (u != 0 or a != 0), and the antiunitary ones (kappa
composed with any of them, which conjugates coefficients and fixes the
real target). One
item per G'-orbit therefore suffices, and a hit on a representative
transports to a hit on every member. For the hidden classes the same
holds for the pair (cover, flats) since the flats are preserved pointwise
by every C (A = identity), and the permutations of S act on the flats as
lists5.flat_tables already uses.

### 9.3 Orbit counts (measured)

orbits5.py canonicalizes every listed item under a permutation group of
the dictionary (the least sorted image, computed on the cosets Stab(a0)
o g_t over the members t in the lowest state orbit a0, which is exact)
and counts the stabilizer of each item; per-route records in
`results/D72_rank5/orbits/orbits5_D72_<group>_<route>.json`, the unions
in `orbits5_D72_Gp.json` and `orbits5_D72_G.json`, representatives in
`data/orbits5_D72_<group>.npz` (sha256 of the representatives in the
json). Perlmutter, debug queue, jobs sd-d72b-orbits-* (about 4.5
node-hours including three timed-out attempts whose code pickled or
gathered the group per worker).

| list | listed | distinct | orbits under G (384) | orbits under G' (24,576) |
|---|---|---|---|---|
| R1 | 7,123,864 | 4,805,521 | 763,929 | 505,519 |
| R1' | 13,442 | 13,442 | 1,456 | 1,398 |
| R2 | 16,562,349 | 15,323,249 | 399,672 | 235,112 |
| R3 | 52,133,883 | 52,133,883 | 185,974 | 23,176 |
| class B (union) | | 70,352,543 | 973,560 | 540,347 |
| class C (repeated) | 2,580,532 | 2,580,532 | 633,260 | 297,805 |

Reduction factors for class B: 72 under G, 130 under G'; the gain of G'
over G is 1.8 overall (1.5 on R1, 1.7 on R2, 8.0 on R3, 2.1 on class C).
R3, the 74 percent of the list, collapses to 4 percent of the orbits;
R1 and R2 overlap heavily (224,737 of the 540,347 class-B orbits come
from both). kappa = 2 orbits: 1,398 (all of R1'). Stabilizer orders of
the class-B orbits under G': the mode is 1,024 (273,018 orbits, orbit
size 24), then 512 (95,858), 256 (40,161), 2,048 (34,736); only 2,059
orbits have stabilizer at most 2. Under G the mode is 16 (280,037) and
178,034 orbits have trivial stabilizer. Class C under G': 295,965 of
pattern (2,1,1,1), 915 each of (2,2,1) and (3,1,1), 5 each of (3,2) and
(4,1).

### 9.4 Heavy items

The 94 measured class-B items of NOTES 8.15 (R1 and R2 only; R3 was
listed after the measurement) lie in 94 distinct orbits under both
groups, so the sample is not inflated by repeats. 54 percent have a
solution at the first processed point (the weight-one point 100): those
cost 333 s on average (R1 308 s, R2 346 s), the dead ones 20 s (R1 22 s,
R2 18 s). The alive fraction is the same on both routes (R1 18 of 34, R2
33 of 60). It is strongly tied to the base states: of the 26 measured
items containing u_{4,0} or v_{4,0} (dictionary indices 1285 and 21746,
the states of the depth-2 pair), 24 are alive (92 percent, mean 327 s);
of the other 68, 27 are alive (40 percent, mean 137 s). By stabilizer
order under G' the alive fraction is 100 percent at order 512 (6 items),
83 percent at 256 (6), 31 percent at 1,024 (13), 20 percent at 64 (10);
with 94 items these are indications only. The compiled first-point
filter (cpp5/point_filter.cpp, 0.85 s per cover on the laptop) agrees
with the records on which items are dead (94 of 94) and on the count for
the dead ones; for alive items it counts option combinations mod 65521
(hundreds to tens of thousands) where the matcher records distinct
solutions, so only the alive/dead decision is used. First-point
statistics on the orbit representatives themselves (firstpoint5.py,
job sd-d72b-firstpoint) are in 9.5.

### 9.5 First-point statistics on the representatives (measured)

firstpoint5.py (job sd-d72b-firstpoint 59320270, 0.4 node-hours): the
compiled first-point filter on 992 representatives per route under G',
drawn by seed 1 from `data/orbits5_D72_Gp.npz`; record
`results/D72_rank5/orbits/firstpoint5_D72_Gp_1_summary.json`.

| route | representatives | alive at the first point | alive fraction | median count (alive) |
|---|---|---|---|---|
| R1 | 992 of 505,519 | 529 | 0.53 | 384 |
| R1' | 992 of 1,398 | 707 | 0.71 | 14,490 |
| R2 | 992 of 235,112 | 585 | 0.59 | 384 |
| R3 | 992 of 23,176 | 537 | 0.54 | 892 |
| repeated (class C) | 992 of 297,805 | 439 | 0.44 | 824 |

The alive fraction of the representatives (0.53 to 0.59 on the kappa = 1
routes, 0.71 on the 1,398 kappa = 2 orbits of R1') equals the 0.54 of the
pre-reduction sample: the heavy items do not concentrate in a route and
do not thin out under the reduction, so the per-orbit cost is the
pre-reduction mean to within the sampling error, and the saving is the
orbit count alone. For class C the representatives are alive more often
(0.44) than the items of the measured sample (0.27, NOTES 8.15), so the
class-C estimate rises per item. The filter itself costs 15 s per item on
a shared Perlmutter core (0.85 s on the laptop), which is why it is not
used as a production pre-filter: the dead items cost the slice matcher
about 20 s anyway.

### 9.6 Matcher cost on the representatives and the production plan (measured, 2026-10-04)

measure5.py with MEASURE5_ORBITS=Gp (job sd-d72b-measure-orb 59320504, 0.45
node-hours; records `results/D72_rank5/measure/{B,C}_orbGp_7_*.json` and
the two `_summary.json`): 24 representatives per route tag of class B and
per pattern of class C (seed 7), the production matcher path of batch5
(slice matcher under a 300 s first cap, then the hidden matcher without
hidden term), cover cap 1,500 s, 312 processes on one node (so each
process had about 0.8 of a hardware thread; the seconds below are wall
seconds under that load, and a node processes about 256 such items at
once in production).

| class, route tag | orbits | sampled | undecided at 1,500 s | mean s | median s |
|---|---|---|---|---|---|
| B, R1 only | 280,782 | 24 | 0 | 160 | 54 |
| B, R1 and R2 | 224,737 | 24 | 0 | 259 | 57 |
| B, R2 only | 10,299 | 24 | 0 | 481 | 431 |
| B, R3 only | 23,131 | 24 | 5 | 575 | 456 |
| B, R1' (kappa = 2) | 1,160 | 24 | 5 | 944 | 1,040 |
| B, R1' with R3 | 162 | 24 | 11 | 830 | 760 |
| B, R1' with R2 and R3 | 68 | 24 | 24 | over the cap | |
| B, R1' with R2 | 8 | 8 | 8 | over the cap | |
| C, (2,1,1,1) | 295,965 | 24 | 0 | 153 | 0.5 |
| C, (2,2,1) | 915 | 24 | 8 | 694 | 538 |
| C, (3,1,1) | 915 | 24 | 9 | 583 | 38 |
| C, (3,2) | 5 | 5 | 4 | over the cap | |
| C, (4,1) | 5 | 5 | 3 | over the cap | |

No hit on any of the 258 items. The 96 percent of the class-B orbits on
the kappa = 1 routes R1, R1 and R2, and R2 are all decided within 1,500 s
at 160 to 480 s; the representatives cost more than the pre-reduction
items (190 s mean in NOTES 8.15, measured at one process per core) because
the orbits with large stabilizers, which are over-represented among
representatives, are the symmetric covers that are alive at the first
point, and because of the load. The kappa = 2 orbits (1,398, all of R1')
and the class-C patterns with two repeats are the slow classes: a cover
cap of 14,400 s is set for them in production, and their total is
bounded by 2,100 items at that cap, 33 node-hours.

Estimate for production at 256 processes per node (node-hours = total
seconds / 256 / 3,600), with the measured means, 900 s for R3 and the
cap for the undecided classes:

| stage | items | s per item | node-hours |
|---|---|---|---|
| census, remaining units | 56 of 3,221 | | 1.2 (3,186 units done under sd-d72, about 20) |
| A | 810,769,657 covers (measured: the complete census, depth >= 2) | 0.127 (measured on 8,000 survivors through a5, 64 processes; median 0.072, max 7.0) | 150 to 220 |
| B | 540,347 | 160 to 1,500 by route | 150 |
| C | 297,805 | 153; two-repeat patterns at the cap | 60 |
| H4 | 416,723 | 33 (NOTES 8.15) | 30 |
| H3 | 3,330 | 168, wider caps | 30 |
| P3 | 3,330 | 2,000 laptop-seconds per base | 30 |
| H2, P2 | 6 + 6 | | 5 |
| aggregate with 3 seeded re-runs per stage | | | 5 |
| total | | | about 470 to 580 |

The census came out at 8.1 x 10^8 class-A covers at depth >= 2 (the 8.15
guess was 1 to 2 x 10^8; depth histogram 0: 9.2e7, 1: 2.1e8, 2: 4.3e8,
3: 3.2e8, 4: 5.2e7, 5: 4.0e6, 6: 2.5e5, 7: 4,170; 3.1e8 discarded at
depth <= 1), so stage A is the largest stage after all. Against the 600
node-hour cap of the production decision the point estimate (about 500)
fits with a margin of about 100; the production chain is capped at 576
node-hours by its resubmission limit (8 nodes, 6 jobs of 12 h each), so
an overrun ends in an incomplete run, not in an overspent budget. The
plan:

1. Lists: `data/lists5_D72_orbits_Gp.json` (lists5_orbits.py; sha256
   f90cff07406213b6...) replaces the class-B and class-C lists by the
   representatives and records the group, the generators' hash, the
   representatives' hash, and the orbit sizes; the hidden-stage lists and
   the flat tables are unchanged. The partition records the file name
   and the orbit_reduction block; aggregate5 re-derives the group with
   symmetry5.py, checks every representative is canonical, and
   canonicalizes samples of the original route parts into the
   representative set (check_orbit_reduction).
2. Controls: orbit_controls.py (24 transport checks on planted B1, B2,
   C2111, C221, C311 decompositions, random elements of G' with twists
   and conjugation, the matcher at the image cover on the transported
   target: ALL RECOVERED, laptop log in results/D72_rank5/orbits/), the
   planted and witness controls of NOTES 8.15 unchanged.
3. Partition: `partition5.py D72 --lists lists5_D72_orbits_Gp.json
   --target-s 3600` once the census summary is complete; batches of
   about one hour so that a batch lost to a job's end is cheap to redo.
4. Production: nersc/batches.sbatch, 12 h regular jobs, 192 workers per
   node, resume by batch record, self-resubmitting, job names
   sd-d72-prod-<part>; flags --cover-cap 14400 --first-cap 600
   --second-cap 600 --config-cap 3600; no wall-clock logic inside a
   matcher. Then aggregate5 with 3 seeded re-runs per stage and
   certificate5. Launched 2026-10-04 17:16 UTC (jobs 59324902 to
   59324909, held until the class-A rate was measured, released 18:05
   UTC): partition5 sha256 2cfbfd66098e62b6 (1,303,816 items, 167,745
   batches), census summary content sha256 1720664ed3e1d178 (3,404 unit
   files after the quarantine of 21 bogus records of the old chain's
   merged unit lines). The stage A batches read their 20,000 covers from
   memory-mapped per-unit caches (census5.py D72 cache; deep5.load_unit),
   not from the 42 GB of unit files.
