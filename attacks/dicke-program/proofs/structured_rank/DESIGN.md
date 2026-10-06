# Structured rank of W_a (x) W_b: design, counts, costs

Status: 2026-10-01. Private. Companion to `structured_rank.tex` (statements and proofs)
and `README.md` (code map). All numbers are measured or marked as estimates; see the "Records" section for files and hashes.

## 1. Definition and what is proved

psi_{a,b} = W_a (x) W_b is the indicator of the strings of bidegree (1,1) on L u R,
n = a + b qubits. Its Pauli symmetry group is {I, Z_L, Z_R, Z_L Z_R} with Z_L psi =
Z_R psi = -psi (Note 6e). The structured dictionary is

    D(a,b) = { stabilizer states s on n qubits : Z_L s = -s, Z_R s = -s },

the stabilizer states supported on (odd, odd) strings, up to scalars. The structured
rank is the rank of psi_{a,b} over D(a,b).

Proved (structured_rank.tex, Theorem 1 and Propositions 2 and 3):

- Every term of every optimal decomposition of psi_{a,b} lies in D(a,b); of the four
  eigenvalue patterns of (Z_L, Z_R) only (-1,-1) occurs. The argument is Note 6e,
  Lemma 1 (symmetries pass to the terms) plus the vanishing of the restriction of psi
  to the other three parity classes and the independence of the terms. Minimality
  alone does not suffice: |11> = (|00> + |11>) - |00> is a minimal decomposition of
  psi_{1,1} whose first term is not a Z_L eigenvector.
- Hence chi(psi_{a,b}) = rank over D(a,b): structured rank is the true rank computed
  over a smaller dictionary, a proved pruning.
- The parity compression U_a (x) U_b (CNOTs of every qubit of a block into its first
  qubit) maps D(a,b) bijectively onto the full dictionary on a + b - 2 qubits and
  psi_{a,b} to |11> (x) g_{a-1} (x) g_{b-1}. So |D(a,b)| = N_{a+b-2}, and the
  structured rank is chi(g_{a-1} (x) g_{b-1}), the quantity the project already
  computes in Note 6e and proofs/gamma_3b_exact.tex. The Pauli symmetries prune the
  dictionary by exactly the factor 4 (2^{n-1} + 1)(2^n + 1) and by nothing more; the
  remaining Clifford symmetries (S_a x S_b, S^{(x)a}, K_a, side swap) permute
  decompositions and fix no term (Note 6h), so no further per-term restriction comes
  from symmetry.
- Slices along a qubit of L map D(a,b) into D(a-1,b) u {0} (slice x_p = 0) and into
  X_i D(a-1,b) u {0} (slice x_p = 1); in the compressed picture, slices of stabilizer
  states are stabilizer states, so every level of a slice-and-lift recursion stays in
  a structured dictionary automatically.

Not proved, and not used in any exclusion (heuristic restrictions, kept apart): a
bound on the dimension of a term, on its support off the layer, or on its separability
structure. A computation over a heuristically restricted dictionary can only find
decompositions (upper bounds); it cannot exclude a rank. None was run.

Verification of the lemma on the stored decompositions (`verify_lemma.py`,
`results/lemma_checks.json`): every term of the two optimal decompositions of psi_{3,3}
(census of g_2 (x) g_2, and ww_3_3_r3_seed1.npz), of the stored optimal decomposition
of psi_{4,4} (ww_4_4_r4_seed1.npz), and also of the stored non-optimal decompositions
at (3,6), (4,6), (5,5), is a stabilizer vector supported on (odd, odd) strings, a
(-1,-1) eigenvector of (Z_L, Z_R), has even weight on each side for every X-part of its
Lagrangian, and compresses to a stabilizer vector; the compressed terms sum to
g_{a-1} (x) g_{b-1} with the exact coefficients. The stored (3,4) list did not exist
before this work; the complete list of optimal decompositions of psi_{3,4} produced here
(Section 4) is checked the same way (`analyze.py`, all terms in D(3,4)).

## 2. Counts

| cell  | D(a,b) = N_{a+b-2} | full N_{a+b}       | ratio      | orbits under S_a x S_b          |
|-------|-------------------:|-------------------:|-----------:|--------------------------------:|
| (3,3) | 36,720             | 315,057,600        | 8,580      | 1,763 (Burnside, exact)         |
| (3,4) | 2,423,520          | 81,284,860,800     | 33,540     | 26,370 (Burnside, exact)        |
| (4,4) | 315,057,600        | 4.18e13            | 132,612    | 747,572 (Burnside, exact)       |
| (3,5) | 315,057,600        | 4.18e13            | 132,612    | 612,898 (Burnside, exact)       |
| (4,5) | 81,284,860,800     | 4.29e16            | 527,364    | >= 2.82e7 (= D / 2880)          |
| (3,6) | 81,284,860,800     | 4.29e16            | 527,364    | >= 1.88e7 (= D / 4320)          |
| (5,5) | 4.18e13            | 8.79e19            | 2,103,300  | >= 2.90e9 (= D / 14400)         |
| (5,6) | 4.29e16            | 3.60e23            | 8,400,900  | >= 4.96e11                      |
| (6,6) | 8.79e19            | 2.95e27            | 33,579,012 | >= 1.69e14                      |

Ratio = 4 (2^{n-1} + 1)(2^n + 1). The Pauli symmetries act trivially on D(a,b), so the
orbits under S_a x S_b x (Pauli symmetries) are the S_a x S_b orbits. Orbit counts are
by Burnside's lemma, with the fixed states of each conjugacy class (cycle-type pair)
counted exactly in a streaming pass over the compressed dictionary (`orbits.py`); the
lower bounds are |D| / |S_a x S_b|. Brute-force checks of |D(a,b)| by filtering the
full dictionary for (odd, odd) support: (2,2) 60 = N_2, (2,3) and (3,2) 1,080 = N_3 (four
and five qubits, `verify_lemma.py`), (3,3) 36,720 = N_4 (six qubits, `orbits.py 4 4
--check33`, streaming over all 315,057,600 six-qubit states).

## 3. Architecture

Everything runs in the compressed picture on m = a + b - 2 qubits (g3b conventions:
`gg_A_B` = g_A on the low A qubits, g_B on the high B qubits), which is the structured
dictionary by Proposition 2. Decompositions are stored as normalized Gaussian-integer
terms with exact Q(i) coefficients; every lifted term passes the direct stabilizer test
(flat support, equal moduli, Z_4-quadratic phase); sums are checked exactly; records
carry sha256.

### 3.1 All-visible lift (equal ranks along the slice)

If gamma(a-1,b) = gamma(a,b) = r, every r-term decomposition of gg_{a-1}_{b-1} restricts
along a qubit of the g_{a-1} factor to an optimal decomposition of gg_{a-2}_{b-1}
(Note 5, Lemma 4, item 4), and the other slice of each term is 0 or mu P (base slice):
1 + 4 2^{m-1} options per term. `avlift.py` lifts the complete base list by meet in the
middle on exact integer keys (terms scaled by the common denominator of the exact
coefficients). Cost per base decomposition: two tables of (1 + 4 2^{m-1})^{r/2} keys.
Measured: r = 4, m - 1 = 4 (65 lifts): 65^4 = 1.8e7 patterns in < 0.1 s; m - 1 = 5
(129 lifts): 129^4 = 2.8e8 patterns in about 0.1 s; m - 1 = 6 (257 lifts): 257^4 =
4.4e9 patterns, 0.58 s (pilot). Controls: planted lifts of listed decompositions are
recovered; the stored (4,4) decomposition is recovered from its base slice.

Cells reachable by all-visible lifts alone from the (3,4) list: (4,4) (rank 4 = 4), and
the rank-4 decision at (4,5) (a four-term decomposition of gg_3_4 would restrict to the
rank-4 list of gg_3_3). The pilot (Section 4) is exactly this chain.

### 3.2 One-up lift (rank increases by one along the slice)

If chi(base) = r - 1, Proposition 4 of the note gives the trichotomy for an r-term
decomposition: (A) one invisible term (base slices form an optimal decomposition of the
base plus a term |1> (x) v with v = phi_1 - sum c_j v_j a ray); (B2) all base slices
nonzero spanning r - 1 dimensions (an optimal decomposition plus a ray in its span; one
free coefficient, pinned by the proportionality of two lift sums); (B1) all base slices
nonzero and independent (a minimal non-optimal r-term decomposition of the base).
`oneup.py` implements (A) and (B2) from the complete optimal list of the base and (B1)
from AllDec(base, r). (A) and (B2) are cheap (65^3 patterns per base decomposition at
m - 1 = 4; (B2) also scans the dictionary for rays in the span of each optimal
decomposition). (B1) is the cost.

The product decomposition (t_1 + t_2) (x) (t'_1 + t'_2) of psi_{3,4} is of type (B1)
along every qubit of R, so (B1) is the generic case for product-like decompositions,
not a corner case.

### 3.3 AllDec: all minimal r-term decompositions, by the item method

AllDec(phi, r) is the item method of Note 6e one level up (g3b.py for r = 4, optimal):
for each Hermitian Pauli Q with nonzero X-part and each sign (I(m) = 2 (2^m - 1) 2^m
items on m qubits, reduced to orbit representatives under the block permutations), the
killed term is recovered from the fibers of the survivors' projections, which span
v = Pi phi. With S' the survivors of nonzero net coefficient and K' the rest, the
branches are indexed by (|S'|, dim span S', chi(v)):

| chi(v)  | branch                                              | primitive                         | status            |
|---------|-----------------------------------------------------|-----------------------------------|-------------------|
| r - 1   | r-1 independent survivors                            | AllDec_opt(v, r-1), fibers, ray test | g3b regular     |
| r - 2   | r-2 independent survivors, residual rank <= 2       | enumerate_rank2 after the rank-2 filter | g3b degenerate |
| r - 2   | r-1 survivors spanning r-2 dims (incl. repeats)     | two-term decs of v, rays in a 2-span, one-parameter lemma | g3b degenerate |
| r - 3   | r-3 independent survivors, residual rank <= 3       | enumerate_rank3_all on the residual | easy, not written |
| r - 3   | r-2 survivors, one parameter, residual rank <= 2    | one-parameter rank-2 (P1)         | not written       |
| r - 3   | r-1 survivors, two parameters, residual a ray       | two-parameter ray lemma (P2)      | not written       |

At excess e = r - chi(phi) the branches needed are those with chi(v) >= r - 1 - e - (how
far the item projects down). The precheck classes decide which are needed for a given
target: gg_2_2 (rank 3) has chi(Pi phi) in {3, 2} for all 480 items (432 and 48), so
AllDec(gg_2_2, 4) needs only g3b's regular and degenerate paths, with the single change
that a pair residual may itself be a ray (phi has rank 3), whose two-term decompositions
are then enumerated too (`alldec.py`). gg_2_3 (rank 4) has chi(Pi phi) in {3, 2} (1922
and 62 items), so AllDec(gg_2_3, 5) needs P1 and P2 at 62 items.

Unit cost: the rank-3 enumerator C_3(m) (enumerate_rank3_all: 2 I(m) projections, each
with a two-term enumeration over all 4^m Paulis, fibers, one-parameter candidates;
about 4 x 16^m dictionary lookups). Its cost and output depend strongly on the excess
of its input: on the rank-3 vector g_2 (x) g_2 it returns the 2 optimal decompositions
in 3.4 s, while on the rank-2 projection v = Pi phi of the degenerate item 1 of gg_2_2 it
returns 11,080 independent three-term decompositions (5,206 two-term enumerations, 540 s
on the laptop; profile: 370 s in enumerate_rank3_all, 110 s in the fiber lifts of the
triples, the rest in the pair and one-parameter branches), and the item yields 9,206
four-term decompositions. The number of minimal non-optimal decompositions, not the
dictionary, is what grows with the excess. About two thirds of the time is Python-level
per-vector key hashing (normalize_codes called once per vector); vectorizing it would
gain a factor 2 to 3, no more.

### 3.4 Symmetry

Items are reduced to orbit representatives under the block permutations of the
compressed qubits (S_{a-1} x S_{b-1}: 376 of 1,984 at gg_2_3, 182 of 480 at gg_2_2).
The full S_a x S_b acts on the compressed picture by Cliffords (the permutations
moving the parity qubit become CNOT circuits) and also permutes items and
decompositions (Note 6h, Theorem 1). In the uncompressed picture an item is a class
of (u, v, eps) with u of even weight on each side modulo (u, v, eps) ~ (u, v + 1_L,
-eps) ~ (u, v + 1_R, -eps), on which S_a x S_b acts by permuting bits; the orbit
counts (`item_orbits.py`) are

| cell  | items  | orbits, block permutations (g3b) | orbits, full S_a x S_b | saving |
|-------|-------:|---------------------------------:|-----------------------:|-------:|
| (3,3) | 480    | 182                              | 42                     | 4.3    |
| (3,4) | 1,984  | 376                              | 85                     | 4.4    |
| (4,4) | 8,064  | 768                              | 172                    | 4.5    |
| (3,5) | 8,064  | 670                              | 128                    | 5.2    |
| (4,5) | 32,512 | 1,360                            | 251                    | 5.4    |

Not implemented (it needs the compressed Clifford action to map the found
decompositions back across the orbit); listed as an available saving of a factor 4 to 5
on the top level of every item phase. Inside a sub-item (AllDec of a projected vector)
no symmetry is available.

## 4. Runs, measurements, and results

Unit timings (laptop = M-series at nice 19, one process; pod = 32 vCPU at nice 19 under
a 29-worker load from the gamma(3,5) chain, so pod times are 2 to 3 times laptop times):

| sub-task                                             | m | time           | source                     |
|------------------------------------------------------|---|----------------|----------------------------|
| C_3(4): enumerate_rank3_all(g_2 (x) g_2)             | 4 | 3.4 s laptop   | this work                  |
| C_3(5): rank-3 search of g_2 (x) g_3, all items       | 5 | about 50 s laptop | w_product_additive_data/gg_2_3.log |
| rank-4 item, excess 0 (gg_2_3), regular (class 3)    | 5 | 82-2,467 s pod, median 125 s; 401 four-term records per item on average | chain item records (first 281) |
| rank-4 item, excess 0 (gg_2_3), degenerate (class 2) | 5 | pending (the chain's 19 OOM-killed items are rerunning; none finished at the time of writing) | chain item records |
| rank-4 item, excess 1 (gg_2_2), regular, 360 decs    | 4 | 4.7 s laptop, 12.7 s pod | alldec4 items     |
| rank-4 item, excess 1 (gg_2_2), degenerate (class 2), about 9,200 decs each | 4 | 490 s laptop; 1,086 s median, 1,540 s max pod (first 4 of 24) | alldec4 items |
| AllDec(gg_2_2, 4): 182 representatives, 16,080 decompositions | 4 | 5.88 pod CPU-h (items 8 s to 2,545 s, median 26 s) | results/alldec4_gg_2_2.json |
| one-up lift gg_2_2 -> gg_2_3, cases A + B2           | 4 | 26 s laptop    | results/oneup_gg_2_3.json  |
| one-up lift, case B1 (lift of 16,080 AllDec decompositions, 2.9e11 patterns) | 4 | 741 s pod | results/oneup_gg_2_3.json |
| all-visible lift per base decomposition, 129 lifts (11,208 decs of gg_2_3 -> gg_3_3) | 5 | 0.44 s pod | avlift_oneup_gg_3_3 |
| all-visible lift per base decomposition, 257 lifts (gg_3_3 -> gg_3_4) | 6 | 0.64 s pod | avlift_oneup_gg_3_4 shards |
| C_3(6): enumerate_rank3_all on a six-qubit projection (item 0 of gg_3_3, class 3, support 24) | 6 | 1,267 s pod, 8.1e7 lookups; the double-hash table took 783 s to build and the process peaked at 16.9 GB RSS, above the 12 GB allowance (the pod's cgroup was at 18 GB in total at the time) | results/time_rank3_6q_gg_3_3_0.json |
| Burnside pass over the dictionary                    | 5 | 4 s laptop     | orbits_3_4                 |
| Burnside pass over the dictionary (25 and 21 classes) | 6 | 4,837 s and 3,401 s pod | orbits_4_4, orbits_3_5 |

Results:

- Complete list of optimal decompositions of psi_{3,4}: 11,208 decompositions, 483 orbits
  under S_3 x S_4 (orbit sizes from 1 to 144). Obtained by the one-up lift from psi_{3,3}
  (`oneup_gg_2_3.json`, sha256 7394285d29dec952), and independently by the chain's item
  method at excess zero on gg_2_3 (all 1,984 items through 376 representatives, content
  digest 29930ae532d7b816, `chain_decompositions_gg_2_3.json`, finished 2026-10-03 03:17 UTC
  after its 19 OOM-killed degenerate items were rerun at about 12 h each). The two lists
  agree exactly as sets of normalized term sets: 11,208 in common, none only in one of them
  (`logs/compare_gg_2_3.log`, `oneup.py compare`). Since the two enumerations share only
  the five-qubit dictionary and the rank-3 enumerator, the completeness caveat below is
  discharged for the (3,4) list and everything built on it: the (4,4) list, gamma(3,5) =
  gamma(3,6) = 5, and gamma(4,5) >= 5. The chain's own lifts give the same two
  certificates for (3,5) and (3,6). Case A gives 114, case B2 gives 0 (the
  only rays in the span of either optimal decomposition of the base are its three terms),
  case B1 gives 11,094 from the 16,080 minimal four-term decompositions of g_2 (x) g_2
  (`alldec4_gg_2_2.json`, sha256 89c0e3c8fd75ef11; 182 representatives, 158 regular and 24
  degenerate, 0 refused, 295,882 records before the group, 5.88 pod CPU-h, three seeded
  re-runs match). The chain's independent item-method list is compared by phase 2 when it
  lands (`compare_gg_2_3.log`). Every term lies in D(3,4) (analyze.py). Term dimensions are
  at most 5; 7,224 decompositions have terms on all four bidegree classes (1,1), (1,3),
  (3,1), (3,3), 3,471 on two, 432 on three, and 81 are supported on the layer alone.
  Separability (`analysis_psi34.json`, sha256 83ae8488e970a90b): (drop L, drop R) =
  (2,2) for 7,114 decompositions, (1,2) for 3,370, (2,1) for 532, (1,1) for 192; the
  largest c is 2/3 for 10,484, 1/2 for 532, and 1/3 for 192. So every optimal
  decomposition of psi_{3,4} is 1/3-separable and 192 of them are not c-separable for any
  c > 1/3: the value 1/3 of quadratic_weight2.tex is tight at (3,4) over the complete list.
  For 30 decompositions the drop (L) exceeds the number of annihilated terms (a projection
  merges terms without killing them), which did not occur on the five stored
  decompositions.
- Complete list of optimal decompositions of psi_{4,4}: 39,453 decompositions, obtained by
  the all-visible lift of the 11,208 decompositions of psi_{3,4} along a qubit of L
  (3.10e12 lift patterns by meet in the middle on exact Gaussian-integer keys, 4,946 s on
  one pod core; `avlift_oneup_gg_3_3.json`, sha256 3749f9214c3bec7f). Controls
  (`logs/avlift_oneup_controls.log`): the stored optimal decomposition of psi_{4,4}
  (ww_4_4_r4_seed1.npz) restricts to a member of the (3,4) list and is one of the four
  lifts of that member; three planted lifts at each of the two levels (129 and 257 lifts
  per term) are recovered. Orbits under S_4 x S_4 and separability drops
  (`analysis_psi44.json`, sha256 e916ffceb34087b2): 597 orbits (sizes 1 to 288; no orbit is
  regular, so every optimal decomposition has a nontrivial stabilizer in S_4 x S_4). Every
  term lies in D(4,4); term dimensions are at most 6; 37,296 decompositions have terms on
  all four bidegree classes, 2,112 on two, and 45 are supported on the layer alone.
  Separability: (drop L, drop R) = (2,2) for 35,785 decompositions and (2,1) or (1,2) for
  1,834 each; the drop equals the number of annihilated terms in every case; the largest c
  is exactly 1/2 for all 39,453. So every optimal decomposition of psi_{4,4} is
  1/2-separable and none is c-separable for c > 1/2. Over the three cells with complete
  lists the uniform value is min = 1/3, attained at (3,3) (both decompositions) and at
  (3,4) (192 of 11,208).
- gamma(4,5) >= 5, hence gamma(4,5) in {5, 6}: the lift of the 39,453 optimal
  decompositions of psi_{4,4} along a qubit of R (257 lifts per term, 4.36e9 patterns per
  base decomposition, 1.72e14 in all, exact Gaussian-integer meet in the middle, two shards,
  22,169 s = 6.2 pod CPU-h) solves no slice equation. Record `avlift_oneup_gg_3_4.json`
  (sha256 12cfd0fb9a68ef50; shard records `avlift_oneup_gg_3_4_shard_{0,1}_of_2.json`,
  merged with every decomposition re-verified), decision line `CERTIFIED chi(gg_3_4) >= 5`
  in `logs/avlift_oneup_gg_3_4.log`. Controls as above (stored (4,4) decomposition and six
  planted lifts recovered). The phase-2 script repeats the comparison with the chain's list
  and the two lifts from that list when the chain's rerun aggregate lands
  (`compare_gg_2_3.log`, `avlift_gg_3_3.json`, `avlift_gg_3_4.json`), and then measures C_3(6).

- gamma(3,5) = 5 and gamma(3,6) = 5 (run 2026-10-02, on request, from the one-up list
  instead of waiting a day for the chain's degenerate items): the all-visible lift of the
  11,208 optimal decompositions of psi_{3,4} to psi_{3,5} along the top qubit of g_4 (129
  lifts per term, 3.10e12 patterns, two shards, 1,260 s = 0.35 pod CPU-h, three planted
  lifts recovered) solves no slice equation, so gamma(3,5) >= 5; record
  `avlift_oneup_gg_2_4.json` (sha256 6d2f7b8b56a388ef; shards 0c2ae0e5e9d86dcd and the
  second shard record), decision line `CERTIFIED chi(gg_2_4) >= 5` in
  `logs/avlift_oneup_gg_2_4.log`, driver `pod_g35.sh`, log `logs/sr_g35.log`. The stored
  five-term decomposition of psi_{3,6} (ww_3_6_r5_seed1.npz, exact identity re-verified in
  lemma_checks.json) gives gamma(3,6) <= 5 and, by restriction, gamma(3,5) <= 5; so
  gamma(3,5) = 5. For gamma(3,6): a four-term decomposition of psi_{3,6} restricts along a
  qubit of R to at most four stabilizer rays spanning psi_{3,5}, impossible since
  gamma(3,5) = 5; so gamma(3,6) = 5 (Note 6e, Problem 1, settled). No lift to psi_{3,6}
  was needed. Both values rest on the completeness of the one-up list (the trichotomy,
  the all-visible lemma, and AllDec(g_2 x g_2, 4) by the item method at excess one);
  the chain's independent list, now complete, agrees exactly (see the (3,4) item above).
  Consistency: the conjecture gamma >= ab/4 predicts >= 4 at (3,5) and >= 5 at (3,6);
  monotonicity gamma(4,5) >= gamma(3,5) = 5 agrees with the (4,5) exclusion above.

## 5. Cost model and estimates

Notation: I(m) = 2 (2^m - 1) 2^m items on m qubits (480, 1,984, 8,064, 32,512 for
m = 4, 5, 6, 7); reps(m) the orbit representatives (182, 376, about 250 to 700, about
1,000 to 3,000); C_3(m) the rank-3 enumerator (3.4 s, 50 s, and 1,267 s measured at m = 4, 5, 6, the last
with the double-hash six-qubit table, against 600 to 1,000 s predicted by the 16^m scaling of
lookups; predicted 4e4 to 1.5e5 s at m = 7 without a dictionary); L(m) = 1 + 4 2^m lifts per term.

- AllDec_opt(phi, 4) on m qubits ~ reps(m) (C_3(m) + fibers) + degenerate items.
  Measured at m = 5: the chain, 23 pod CPU-h for its 357 regular representatives, the 19
  degenerate ones pending.
- AllDec(phi, 5) on m qubits at excess <= 1 ~ reps(m) x I(m) x C_3(m) (one AllDec of
  rank 4 per item, no symmetry inside), plus the branches P1, P2 at items with
  chi(Pi phi) <= 2, plus the lift of the resulting list (count unknown; at m = 4 and
  rank 4 one degenerate item alone yields 9,206 decompositions).
- One-up with (B1) from a rank-(r-1) base on m qubits ~ AllDec(base, r) + |AllDec| x
  (lift of L(m)^{ceil(r/2)} keys).

Cell estimates (CPU-hours; error bars: unit costs within a factor 3, list sizes within a
factor 10, so the totals are order-of-magnitude):

| exclusion                      | route                                                        | estimate            |
|--------------------------------|--------------------------------------------------------------|---------------------|
| (3,5) rank 4 -> gamma(3,5) = gamma(3,6) = 5 (done) | all-visible: (3,4) list -> (3,5)                      | measured: 0.35 CPU-h after the (3,4) list |
| (4,5) rank 4 -> gamma >= 5 (done) | all-visible: (3,4) list -> (4,4) list -> (4,5)             | measured: 1.4 CPU-h for the (4,4) list, 6.2 CPU-h for the (4,5) lift, after the (3,4) list (6 CPU-h by the one-up route; the chain's item route is at 23 CPU-h for 357 of 376 representatives with the degenerate items pending) |
| (4,5) rank 5 (gamma(3,5) = 5 is now known) | all-visible from the complete 5-term list of gg_2_4; that list by one-up from gg_2_3 with B1 = AllDec(gg_2_3, 5) at m = 5: 376 x 2,048 x 80 s = 6e7 s, plus P1/P2 at 62 items, plus the lift of 1e5 to 1e7 decompositions at 2 s each | 2e4 (1e4 to 6e4) |
| (5,5) rank 5 -> gamma >= 6      | by monotonicity if gamma(4,5) = 6 (same cost as the row above); otherwise one-up at m = 7 from a rank-5 base: reps(7) x I(7)^2 x C_3(7) > 1e14 s | > 1e10 |
| (5,5) rank 6 -> gamma = 7       | needs the complete 6-term list of gg_3_4 (if gamma(4,5) = 6): one-up from (3,5) with B1 = AllDec(gg_2_4, 6) at m = 6: 250 x 8,064^2 x 700 s = 1e13 s | > 1e9 |
| (5,6), (6,6)                    | rank >= 6 enumerations at m >= 7                             | far beyond          |

The conjecture gamma(a,b) >= ab/4 predicts gamma(4,5) >= 5 and gamma(5,5) = 7. The first
is the pilot; the second needs the rank-6 exclusion at (5,5), which this architecture
does not reach at any scale considered below.

Caveat on the six-qubit table: it is a probabilistic membership test built for the timing
only. In its self-check against the direct stabilizer test on 200 random phased
indicators, 199 agreed and one did not; the cause was not investigated (the pod was
being shut down), and no exact result of this project uses that table. The exact
exclusions use the five-qubit exact dictionary or the direct test.

### Frontier scale

One node = 64 cores; 1 node-day = 1,536 CPU-h; 10 node-days = 15,360; 100 node-days =
153,600. Scaling to many nodes is embarrassingly parallel over items and base
decompositions (independent processes, no communication), so wall time divides by the
core count and the CPU-hour estimates carry over.

| budget        | cells that fit                                                                                 |
|---------------|------------------------------------------------------------------------------------------------|
| 1 node-day    | the complete (3,4) and (4,4) lists and the (4,5) rank-4 decision (all done here, 14 pod CPU-h in total), the (4,4)-list analysis, every other all-visible lift (e.g. (5,5) rank-4 and rank-5 decisions whenever the ranks do not increase along a slice), Burnside orbit counts at m = 6 |
| 10 node-days  | the complete 5-term list of (3,5) and the (4,5) rank-5 decision (gamma(3,5) = 5 is now known; estimate 13 node-days, inside the error bar); then gamma(5,5) >= gamma(4,5) by monotonicity, and the (5,5) rank-5 decision if gamma(4,5) = 5 (all-visible) |
| 100 node-days | nothing more with certainty (the (4,5) rank-5 decision is the one item inside the error bar of 10 node-days, and its error bar reaches 40) |
| not reachable | (5,5) rank 6 (the conjectured value gamma(5,5) = 7), (5,6), (6,6)                              |

What would change the picture: a proved per-term restriction beyond D(a,b) (Problem 1 of
the note) shrinking AllDec at the rank-increasing slices; or an enumerator of minimal
non-optimal decompositions that avoids the item recursion (every cost above is a power
of I(m) times C_3(m)).

## 6. Records

All records live in `results/` with sha256 fields; logs in `results/logs/`.

| record | content | sha256 |
|--------|---------|--------|
| lemma_checks.json | per-term checks of the stored decompositions, counts at (2,2), (2,3), (3,2) | c3d5f95246e682be |
| orbits_3_3.json | Burnside count, 1,763 orbits | 18e47f7bbef14239 |
| orbits_3_4.json | Burnside count, 26,370 orbits | 4ef4d9a71ba1cc8c |
| orbits_4_4.json | Burnside count 747,572, plus the six-qubit (odd, odd) filter count 36,720 for (3,3) | 0dfb963027b65613 |
| orbits_3_5.json | Burnside count 612,898 | b669bd9ffc35579f |
| alldec4_gg_2_2.json | AllDec(g_2 (x) g_2, 4), complete, 16,080 decompositions | 89c0e3c8fd75ef11 |
| oneup_gg_2_3.json | one-up list of four-term decompositions of g_2 (x) g_3, complete, 11,208 | 7394285d29dec952 |
| chain_decompositions_gg_2_3.json | the chain's item-method list, 11,208, identical to the one-up list | digest 29930ae532d7b816 |
| avlift_oneup_gg_3_3.json | all 39,453 four-term decompositions of g_3 (x) g_3 = optimal decompositions of psi_{4,4} | 3749f9214c3bec7f |
| avlift_oneup_gg_3_4.json | four-term decompositions of g_3 (x) g_4: none; gamma(4,5) >= 5 | 12cfd0fb9a68ef50 |
| avlift_oneup_gg_2_4.json | four-term decompositions of g_2 (x) g_4: none; gamma(3,5) = 5, gamma(3,6) = 5 | 6d2f7b8b56a388ef |
| analysis_psi34.json | orbits, dimensions, separability drops of the (3,4) list | 83ae8488e970a90b |
| analysis_psi44.json | the same for the (4,4) list, 597 orbits | e916ffceb34087b2 |
| time_rank3_6q_gg_3_3_0.json | C_3(6) = 1,267 s on one six-qubit projection | timing only |

## 7. Rank-5 campaign on Perlmutter (2026-10-03 to 2026-10-05, stopped at the measurement stage)

Targets: the rank-5 decision at (4,5) (gamma(4,5) in {5, 6}) and the rank-5 exclusions at
(3,7), (3,8), (4,6). All four reduce to the complete list of five-term decompositions of
gg_2_4 = g_2 (x) g_4 (the optimal decompositions of psi_{3,5}): (3,7) by two all-visible
lifts (gg_2_4 -> gg_2_5 -> gg_2_6, both rank 5 along the slice since gamma(3,5) =
gamma(3,6) = 5 and gamma(3,7) >= 5), (3,8) by one more lift or by restriction if (3,7) is
excluded, (4,5) by the all-visible lift gg_2_4 -> gg_3_4 along a qubit of the g_3 factor
(gamma(4,5) >= 5), and (4,6) by restriction if gamma(4,5) = 6, else by the lift of the
(4,5) list. The list at gg_2_4 is the one-up from the 11,208 at gg_2_3 (rank 4 -> 5): case
(A), one invisible term over the 11,208 bases (129^4 residual-ray tests each); case (B2),
a fifth base ray in the span of a base decomposition; case (B1), the lift of the complete
list AllDec(gg_2_3, 5) of minimal five-term decompositions of gg_2_3.

### 7.1 The slice engine (`slicedec.py`) and what it can and cannot do

`slicedec.py` is a general enumerator AllDec(phi, k) (all decompositions into k independent
stabilizer rays with nonzero coefficients) by slicing along the top qubit, with the base
configurations U = U_0 u E u W (U_0 an independent decomposition of the base slice, E new
directions, W further rays in the span), exact Gaussian-integer arithmetic throughout, hash
joins on exact keys, Lemma 7 for one free parameter, and the two unwritten primitives: P1
(one parameter, residual of rank two, pinned by Lemma 6 and Lemma 7 at some projection) and
P2 (two parameters, residual a ray, the intersection points of the constraint lines). Its
self-test (`selftest`) passes: exact ray test against the dictionary on 3, 4, 5 qubits,
the lift-difference lemma on 300 random lift pairs, Lemma 7, P2 and P1 on planted rows.

Lift-difference lemma (new, used for repeats). If v, v' are two lifts of the same state u
(v, v' in {0} u {mu P u}), then v' - v is zero or a stabilizer ray: v' - v = mu P (R - 1) u
with R = conj(mu) mu' P P' a phased Pauli, and (R - 1) u is 0 or a multiple of u (R in
+-Lag), -2 Pi^{-+}_Q u (R = +-Q Hermitian), or the Clifford image -(1 -+ iQ) u (R = +-iQ).
Hence two visible terms with the same base ray merge into one visible term plus an
invisible term; all repeats reduce to repeat-free configurations with more invisible
terms, and the inverse operations U1 (un-merge onto a visible ray) and U2 (un-merge onto a
new ray with two lifts of opposite coefficients) generate them back. The same lemma holds
for two elements of a fiber T(w, Q, eps) (two Pauli translates of w), so it applies to the
item method as well, where proportional survivor projections play the role of repeats and
killed terms the role of invisible terms.

Three-qubit bottom, the quotient method. On three qubits the slice recursion is useless
(a two-qubit base of dimension four contains every ray in its span), so AllDec(phi, k) on
<= 3 qubits is computed directly: for every (k-2)-subset S of the 1,080 rays with
S u {phi} independent, the two remaining rays t, t' of a decomposition satisfy
c t + c' t' in W = span(S, phi), i.e. their images in the quotient C^8 / W are
proportional, so they lie in one projective class modulo W; the pairs within a class are
candidates, confirmed by an exact solve over Q(i). The linear algebra per subset runs in
the field Z[i]/(p), p = 536870879 (3 mod 4, below 2^29), where proportionality over Q(i)
implies proportionality modulo p (no pair is missed) and, by the Hadamard bound on the
5 x 5 Gaussian-integer minors (below 56 < p), nonzero coefficients and independence are
preserved; each k-set is produced once, from its k - 2 smallest indices. Cross-checks: the
quotient method reproduces the rank-2 and rank-3 enumerations on g_2 (x) g_1 (6 and 3,720),
on the all-ones state |+++> (46 and 2,448 decompositions of a stabilizer state), and on a
random vector (1,944). Cost: 0.20 ms per triple on the laptop at k = 5 (2.1e8 triples,
11.6 CPU-h; a first version with Fractions elimination per subset took 1 ms per triple and
the 30-minute debug probe timed out).

Measured counts, and the consequence. AllDec(g_2 (x) g_1, 4) = 2,750,436 (three qubits,
excess 2; quotient method, 1,742 s on the laptop, `slicedec_gg_2_1_k4.json` + `.npz`,
sha256 af21e32b028ea2a4). Minimal non-optimal decompositions proliferate with the excess:
16,080 at (g_2 (x) g_2, 4) (excess 1, four qubits), 2.75e6 at (g_2 (x) g_1, 4) (excess 2,
three qubits). The slice route to AllDec(gg_2_3, 5) needs, in its all-visible sub-case,
AllDec(gg_2_2, 5) (excess 2 on four qubits), whose own sub-cases need AllDec(gg_2_1, 5)
and the 2.75e6 four-term bases of gg_2_1 each with 33^4 to 33^5 lift patterns: far beyond
any budget. The slice engine is therefore used only where the base has excess <= 1: the
top level gg_2_3 -> gg_2_4 (cases A, B2, U1, U2) and the all-visible lifts. The minimal
five-term list AllDec(gg_2_3, 5) (excess 1 on five qubits) needs the item method, which
keeps the excess at one except at the items whose projection drops the rank by two or
more; `itemdiag.py` measures that structure (exact classes of the 1,984 items of gg_2_3,
the classes of their 1,984 sub-items each, and the Lagrangian coverage scan: an item class
B can be skipped if no stabilizer state has all its X-nonzero Lagrangian items in B,
since every decomposition is listed at every Lagrangian item of every non-basis term).

### 7.2 Perlmutter log (node-hours charged in brackets)

| job | what | result |
|-----|------|--------|
| 59273275 sd-wprod-probe-k4-22 | superseded recursion | cancelled before start [0] |
| 59273819 sd-wprod-probe-q5-21 | AllDec(gg_2_1, 5), Fractions quotient | timed out at 30 min, no output [0.5] |
| 59278176 sd-wprod-probe-q5-21b | AllDec(gg_2_1, 5), finite-field quotient, 128 workers | pending at the time of writing |
| 59279948 sd-wprod-val-k4-22 | AllDec(gg_2_2, 4) by the slice engine vs the 16,080 | timed out at 30 min after the 2,750,436 three-qubit bases (8 min) in the Python pair configurations [0.5] |
| 59281646 sd-wprod-val-k4-22b | the same, C++ kernel, 3 h | 16,080, identical as sets to alldec4_gg_2_2.json (record sha256 74388a489b68007a); 1,698 s, of which the 2.75M three-qubit bases 1,600 s and the slice level 216 s [0.47] |
| 59279949 sd-wprod-diag-23 | item classes and coverage scan of gg_2_3 | completed, see 7.3 [0.92] |
| 59282847 sd-wprod-val-item-23 | AllDec(gg_2_3, 4) by the item engine (85 representatives) vs the 11,208 | timed out at 2 h: 74 of 85 done (chi(v) = 4 items 142 to 190 s, chi(v) = 3 items 142 to 2,090 s growing with the number of rank-3 bases), the 11 class-2 representatives unfinished (rank-3 lists of rank-2 projections, more than 7,000 s each); no record [2.0] |
| 59289729 sd-wprod-val-item-23b | the same with class 2 skipped by the certificate, set comparison on exit | 11,208, identical as sets to oneup_gg_2_3.json (record sha256 c1756dc10f24351f); 2,356 s [0.65] |
| 59289730 sd-wprod-meas-23 | `runtop gg_2_3 5` at representatives 0 (chi(v) = 4) and 13 (chi(v) = 3): per-sub-item costs | failed after 5 s: no k = 5 certificate (the `--export` value was split at its comma, which also truncated `--items`); job commands now go through files [0] |
| 59304863 sd-wprod-cover-23c | the k = 5 certificate | record sha256 7a95aff29a800916: 0 five-term decompositions of phi inside covered u basis (7,624,512 subsets), 418 four-term complement decompositions of v over the 147 representatives with class-1 sub-items; 1,384 s [0.38] |
| 59304864 sd-wprod-meas-23b | the measurement at representatives 0 and 13 | cancelled at 4 h 52 min, see 7.4: 1,443 of the 3,968 sub-items in 14,937 s on 128 workers, about 1,325 CPU-s per sub-item; the per-sub-item checkpoints stayed empty (a defect, fixed), so nothing was kept [5.0] |
| 59321529 / 59321530 sd-wprod-val-subsym-22(n) | phase 1 of `runtop gg_2_2 5` at four representatives with and without the stabilizer reduction of the sub-items | both timed out at 30 min with 238 of 710 and 892 of 1,920 sub-items done (comparison incomplete, checkpoints kept); the lists are large, see the end of 7.4 [1.0] |
| 59323820 sd-wprod-val-rewrite | regression after the phase-1 rewrite (7.5): 16,080 and 11,208 as exact sets; item classes and k = 5 certificate of gg_2_2 | 16,080 IDENTICAL (record sha256 9bb252df6b6b7d70; phase 2 resumed from the earlier checkpoints, so rerun clean in 59367098) and 11,208 IDENTICAL (sha256 4ff7a81dfde7944b); gg_2_2 certificate k = 5 sha256 7e8ee3e5b8bd5444 (4 covered top states, 4 five-term complements of phi, 144 sub-level complements) [1.0] |
| 59323823 sd-wprod-val-subsym-22b | phase 1 of gg_2_2 at k = 5 at representatives 0, 2, 8, 10 with and without the reduction; term-index sets must agree | failed after 161 s: `fullsym` was not bound in the forked worker (imported inside `run_top` only); module-level import, smoke run with 2 workers on a login node (28,518 worker rows re-verified) [0.05] |
| 59367098 sd-wprod-val-subsym-22c | the same, preceded by a clean-directory `runtop gg_2_2 4` regression | timed out at 2 h: the clean regression gave 16,080 IDENTICAL (record sha256 6b88adad50867344, 1,202 s, the rewritten phase 2 exercised); the reduced leg finished (710 orbit tasks in 3,449 s, about 620 CPU-s per orbit representative; AllDec(v, 4) = 19,773 / 45,768 / 217,350 / 37,435 at representatives 0 / 2 / 8 / 10, merges 18 to 33 s); the unreduced leg reached 1,254 of 1,920 (1.9 s wall per sub-item so far, the class-2 sub-items last) [2.0] |
| 59379892 sd-wprod-val-subsym-22d | resume of the unreduced leg (666 sub-items) and `compare-parts`, 6 h | IDENTICAL at all four representatives (pool bases 16,605 / 42,600 / 106,246 / 34,267): the sub-level reduction is validated exactly; the unreduced 1,920 sub-items cost about 400 CPU-s each at four qubits [1.02] |
| 59323824 sd-wprod-meas-23c | representative 13 of gg_2_3 through phase 2: size of AllDec(v, 4), phase-2 cost | cancelled (dependency never satisfied) [0] |
| 59367099 sd-wprod-meas-23d | the same | cancelled (dependency) [0] |
| 59379893 sd-wprod-meas-23e | the same, 6 h | timed out with 7 OOM kills (peak 476 GiB at 128 workers): 323 of 376 sub-item orbits of phase 1 done, see the end of 7.4 [6.0] |

### 7.5 Phase-1 data flow (rewritten 2026-10-04)

Each phase-1 worker handles one sub-item orbit of a representative: it runs the item
enumeration at the orbit representative, maps the list across the orbit by the stabilizer
elements (exact basis permutations of the compressed space), and writes the union as compact
rows to `parts/rep_<r>/sub_<kk>.npz`: the dictionary indices of the four terms (sorted), the
coefficients den c_j as Gaussian integers (the dictionary rows have first nonzero entry 1, so
den c_j is the term's entry there), and den. The parent records the file in the JSONL
checkpoint and, after the phase, merges the files of a representative by the sorted
term-index key (independent terms determine the coefficients, so the key identifies the
decomposition), adds the certificate's complement decompositions and the all-basis
decomposition, filters to the pool, and writes a compact record `base4_rep_<r>.json`
(JSON header with sha256 plus `.npz` payload, readable by `load_record`). Phase 2 keeps the
rank-4 bases compact and expands one base per task. Nothing is re-verified in the parent: the
lists are verified in the workers' collectors, and their images under the stabilizer are
decompositions of v by construction (`compare-parts` checks the with/without equality).


### 7.4 Cost of the item run and the decision

Measured (job 59304864, representatives 0 with chi(v) = 4 and 13 with chi(v) = 3, 128
workers): phase 0 (projections, rank-3 lists) 1,075 s; phase 1, the AllDec(v, 4) enumeration
over the 1,984 sub-items of a representative, 1,443 sub-items of representative 0 (1,820 of
class 3 and 162 of class 2) in 14,937 s, i.e. about 1,325 CPU-s per sub-item. This is the
same computation as one item of the validated run AllDec(gg_2_3, 4) (142 to 2,090 s per item
there, growing with the number of rank-3 bases), so the figure is credible as a mean over
sub-items of mixed base counts; the class-2 sub-items (14 to 22 percent at the chi(v) = 3
representatives) are expected above it.

Without further symmetry the production run has 146,816 sub-items over the 74 active
representatives (132,482 of class 3, 13,794 of class 2, the 392 of class 1 skipped by the
certificate), at least 53,800 CPU-h = 420 node-hours for phase 1 alone against about 480
node-hours left of the 500 cap: no-go as the code stood.

Sub-level symmetry. The projection v of a representative is fixed by the stabilizer of its
item in S_3 x S_4 (orders 1 to 48; orbit sizes 3 to 144), a subgroup of compressed
permutation Cliffords that permutes the sub-items and the decompositions of v exactly, so the
sub-items of each representative reduce to orbit representatives and the lists found there
map across the orbit, exactly as at the top level. Below the top level the items must be
permuted as items (A Pi_Q A^{-1} = Pi_{Q'} with Q' read off from the conjugated Pauli), not
identified by their projections: distinct sub-items share a projection of v, since Q itself
is a Pauli symmetry of v (pairs of sub-items with equal projection: 480 of 1,984 at item 0);
at the top level the buckets are singletons, phi having no Pauli symmetry. Exact counts over
the 74 active representatives: 43,406 sub-item orbits (factor 3.38; the projection-bucket
count 33,214 undercounts). Phase-1 estimate at the measured mean: 43,406 x 1,325 CPU-s =
16,000 CPU-h = 125 node-hours, plus phase 2 (configurations over the rank-3 and rank-4 base
lists, U2 from the 11,208, U1 closures), which was negligible at k = 4 and is unmeasured at
k = 5. Decision: go for the production run AllDec(gg_2_3, 5) with the reduction, once the
with/without comparison at gg_2_2 (jobs 59321529/59321530) is identical, in resumable jobs
with per-sub-item checkpoints (the measurement job's checkpoints stayed empty because
`_pool_map` returned a list after the phase; it is now a generator).

Verdict of 2026-10-04 (after the gg_2_2 comparison jobs): no-go in the present layout. At
four qubits one sub-item of a representative of gg_2_2 yields up to 25,656 four-term
decompositions of v (rep 8, sub-item 107; 9,955 at a class-2 sub-item of rep 0), the JSON
checkpoints reached 317 MB for 63 sub-items, and the parent process, which re-verifies every
orbit image of every decomposition and serializes the lists, is the bottleneck (the two debug
jobs completed 238 and 892 sub-items in 28 minutes on 128 workers). Two consequences: phase 1
needs worker-side compact checkpoints (ray indices and Gaussian-integer coefficients, the
orbit images computed in the workers, the merge by the sorted term-index key, since independent
terms determine the coefficients), and the rank-4 base lists AllDec(v, 4) of the 74
representatives, which drive phase 2, are unmeasured at five qubits and may reach 1e5 to 1e7
each. Charged so far on sd-wprod: 12.9 node-hours. Order of the next steps, if the campaign
continues: the phase-1 rewrite; the completed with/without comparison at gg_2_2 in a 2 h
regular job; one full representative of gg_2_3 through phase 2 (checkpointed, about 5
node-hours) to measure the base-list sizes; only then the full submission.

Measurement of 2026-10-05 (job 59379893, representative 13 of gg_2_3, chi(v) = 3, stabilizer
of order 12, 376 sub-item orbits, 128 workers, 6 h, rewritten data flow of 7.5). Per sub-item
orbit: class 3 (276 done) 1,530 to 2,971 CPU-s, mean 2,180, with 110,614 to 169,953 four-term
decompositions of v found at each and up to 1,004,721 rows after the orbit mapping; class 2
(40 done) 10,815 to 11,760 CPU-s, mean 11,260, with 395,122 found at each and up to 2,172,968
rows; the 5 class-1 sub-items skipped by the certificate cost about 50 s each for their
classification. The 323 finished orbits took 292 CPU-h; the 53 left are the heavy tail, so
phase 1 of this one representative is about 450 CPU-h = 3.5 node-hours, and the node ran out
of memory at 128 workers (peak 476 GiB, 7 workers killed), so a run needs 64 workers or
less per node at the same node-hours. Full-run estimate for AllDec(gg_2_3, 5): phase 1 from
285 node-hours (class-weighted: 39,200 class-3 and 4,080 class-2 orbits at the reduction
factor 3.38) to 405 node-hours (the per-orbit mean of representative 13 times 43,406
orbits); phase 2 unmeasured, over rank-4 base lists of order 1e7 or more per representative
(177M rows before the union at 323 orbits of representative 13), 50 to 250 node-hours at
30 ms per base; in total 340 to 650 node-hours, before the one-up lift to gg_2_4 and the
all-visible lift to gg_3_4 that the gamma(4,5) decision still needs. Charged on the campaign:
23.0 node-hours; remaining under the 500 cap: 477. Verdict: no-go for gamma(4,5) by this
route within the cap, and therefore for (3,7), (3,8), and (4,6), which need the same list.
What is in hand: both engines validated at (g_2 x g_2, 4) and the item engine at
(g_2 x g_3, 4) in the production configuration, the coverage certificates, the exact
sub-level reduction validated with and without at four representatives, and the measured
unit costs above.

| 59289728 sd-wprod-cover-23 | coverage certificate (7.3); 59289461 cancelled before start | k = 4 only (comma truncation), one worker, 2,489 s: 0 symmetry items at the top, 32 covered states, 0 four-term decompositions of phi inside covered u basis; sub-level: 147 of 376 representatives have class-1 sub-items, covered states up to 54 with the symmetry items counted, 55 complement decompositions; record sha256 9e0ffc96927bad75 [0.69] |
| 59289462 sd-wprod-val-runtop-22 | `runtop gg_2_2 4` (phased run) vs the 16,080 | 16,080, identical as sets (record sha256 eed96b12a68e4629); 1,204 s, almost all in phase 0 at the 8 class-2 representatives, phase 2 27 s [0.33] |

### 7.3 Item classes of gg_2_3 and the coverage certificate

`itemdiag.py classes gg_2_3` (job 59279949, record `results/perlmutter/itemdiag_gg_2_3.json`,
sha256 ebb6ca457210cbb0): of the 1,984 items, 998 have chi(Pi phi) = 4 (the precheck's
class 3 is not exact there), 924 have chi(Pi phi) = 3, and 62 have chi(Pi phi) = 2. No item
is a Pauli symmetry of phi. The sub-items of the projections v (1,984 each) have classes
3 : 2 : 1 in the proportions 1,897 : 85 : 0 under the chi(v) = 4 items, 1,696 : 277 : 9
under the chi(v) = 3 items, and 1,890 : 86 of classes 2 : 1 under the chi(v) = 2 items; one
or four sub-items per v (seven for a few) are Pauli symmetries of v.

Consequences for the item run AllDec(gg_2_3, 5). The chi(v) = 2 items are the excess-2 top
level (five-term lists of a rank-2 projection); the class-1 sub-items are the excess-2
sub-level. Both are skipped by the coverage argument of itemdiag.py, which needs two
corrections to the first scan: (i) the Pauli symmetry items of the level's target count as
skipped (nothing is listed at them), which the first scan ignored at the sub-level; (ii) the
32 states found at the top level with every X-nonzero Lagrangian item in class 2 are not
basis vectors, so a decomposition all of whose terms are among those 32 states or the 32
basis vectors could be missed. `itemdiag.py coverage gg_2_3 5` (job 59289461) redoes both
scans with the symmetry items included and enumerates directly, exactly, every five-term
decomposition of phi inside the covered states plus basis vectors and, per representative,
every four-term decomposition of v inside its covered set plus basis vectors; `runtop`
refuses to skip without that record and adds its decompositions back.

