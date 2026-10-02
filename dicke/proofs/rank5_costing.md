# What the filtration theorems remove from the rank-5 exclusion at D(7,2)

Private costing note, 2026-09-30. Sources: `free_weights_and_filtration.tex`
(commit 39bbe84), Note 05b, Note 08c, and the private-dicke NOTES 8.11 and
8.12. Every number below is an estimate unless marked exact; exact counts
come from `rank5_costing_counts.py` (log `rank5_costing_counts.log`, data
`rank5_costing_counts.json`), which reads the census files and the
degenerate lists of the rank-4 run read-only.

## 1. The theorems as constraints on a rank-5 decomposition

Let delta_{7,2} = sum_{j<=5} c_j s_j be a hypothetical rank-5 decomposition.
It is minimal (chi >= 5 by Note 05b), so c_j in Q(i) and the theorems apply.

Depth. Theorem "level counting", item 1, with rho_2(delta_{7,2}) >= 6 gives
D = -min_j v_pi(c_j) >= 2: some coefficient has pi-adic valuation at most -2
(a genuine factor 1/2, not merely 1/(1+i)). Relation (0) then says that the
level-0 terms I_0 = {j : v_pi(c_j) = -D} have supports summing to zero over
F_2, so |I_0| >= 2, and Lemma "small dependencies" classifies the small
cases: |I_0| = 2 forces A_1 = A_2 (the same 7-qubit flat); |I_0| = 3 with
distinct supports forces type (I) (one flat split into two parallel halves)
or type (II) (three double cosets of a codimension-2 subspace); |I_0| in
{4, 5} contains a minimal dependency of size 2 to 5 (sizes 4 and 5 are not
classified in the note). This is the structural condition: the terms at the
top valuation share F_2 reductions, pairwise or as a type (I)/(II) triple.

Pairs. Proposition "pair reduction" adds, for |I_0| = 2 and D = 2, that
rho_2(delta_{7,2} + 1_{A \ Q}) <= 3 with A the common support and Q = Q_1
triangle Q_2 a quadric of A, and Corollary "pair values" kills both kinds of
the pair u_{7,0}, v_{7,0} (r >= 6 and r >= 7).

Translation to the base-slice census. Slice along S = {1,2,3} at 000, base
target delta_{4,2}. The base slice of a primitive term is primitive with the
same coefficient, so the base cover carries the valuations of the visible
terms exactly. A hidden term born at a weight-1 point y satisfies c_h s_h =
(residual at y), and every entry of the residual has valuation >= -D_base
(the target is integral and the visible coefficients have valuation
>= -D_base), so v_pi(c_h) >= -D_base. Two hidden terms born at the same y
can beat this only if their leading digits cancel, which forces equal
valuations and equal supports at y, and then relation (0) on F_2^7 forces
equal 7-qubit supports. Hence:

* D_full = D_base in stages A, B, C, and H4 (at most one hidden term).
* In H3 and H2, D_full = D_base unless two hidden terms form a same-support
  pair of equal valuation below -D_base, born together, with the same flat
  on F_2^7 (hence the same F set and the same translates at every point).

So "D >= 2" is a per-item filter D_base >= 2 wherever the base coefficients
are determined: stage A (independent 5-covers), the 626,041 independent
4-covers of H4, the 3,317 independent 3-covers of H3 (with the hidden-pair
exemption), and the 6 two-covers of H2 (same exemption). It excludes nothing
in stage B (dependent covers, coefficients c_0 + t k with t free: any depth
is reachable by choosing v_pi(t) low), in stage C (repeated bases: the split
of a merged coefficient is free; cancelling pairs: the pair coefficient is
free), or in the dependent and repeated parts of H4 and H3. Restricting the
level relations (0) to (2) to the base slice gives nothing further, because
the base cover is itself a decomposition of delta_{4,2} and satisfies them
automatically. The (u,v)-pair exclusion removes one skeleton per item whose
level-0 base pair is (1285, 21746) = (u_{4,0}, v_{4,0}), namely the lift
with both terms visible at all eight points with identity translates; the
lifts |0> x u_{6,0}, |00> x u_{5,0}, |000> x u_{4,0}, and Pauli-twisted lifts
survive, subject to the rho_2 <= 3 condition.

## 2. Surviving fractions and revised cost

Exact depth counts on the covers in hand (the coefficients are computed
exactly over Q(i) by Cramer on the Gram system with an integer check; the
script confirms relation (0) on every cover with D >= 1):

| base covers | source | covers | D >= 2 | fraction | level-0 structure of survivors |
|---|---|---|---|---|---|
| 2-covers (H2) | complete | 6 | 1 | 16.7% (exact) | the pair (u_{4,0}, v_{4,0}) |
| 3-covers (H3) | complete | 3,317 | 1,411 | 42.5% (exact) | 1,228 same-support pairs, 47 type (I), 136 type (II) |
| 4-covers (H4) | pivots 0, 1, 240, 340 | 8,572 | 2,456 | 28.7% | 2,433 pairs, 11 (I), 10 (II), 2 four-term |
| 4-covers (H4) | pivot 2 (earlier run) | 580 | 296 | 51.0% | 192 pairs, 50 (I), 40 (II), 14 four-term |
| 5-covers (A) | pivots 337 to 354 | 23,072 | 11,556 | 50.1% | 9,258 pairs, 1,099 (II), 1,055 four-term, 144 five-term |
| 5-covers (A) | pivot 320 | 586 | 586 | 100% | 122 pairs, 352 (II), 60 four-term, 52 five-term |

The 5-cover enumeration on pivot 340 reproduces the 1,103 covers of NOTES
8.12. The 4-cover sample is 1.5% of the census and skewed to the early
pivots, which carry the count; the 5-cover sample is late pivots only. Taken
together: stage A survives at an estimated 30 to 60%, the independent part
of H4 at 30 to 50% (basis: the two 4-cover samples), H3 at 42.5% outright
plus 57.5% reduced to the hidden-pair class, H2 at 1 of 6 plus 5 reduced.
Among the surviving 5-covers, 80% have a same-support level-0 pair, and of
those pairs 75% are Pauli translates of one another (support size 4: all;
size 8: 550 of 2,874) and 50% have equal coefficient modulus. The survivors
are therefore enriched in the Pauli-related bases of NOTES 7 and 8.3 and the
same-support pairs of 8.7, the classes behind every timeout of the rank-4
run; the per-item rates below are the rank-4 averages and should be
re-measured on survivors before a launch.

Cost, with the item counts and rates of NOTES 8.12 (rates measured at rank 4,
taken as lower bounds). "Kernels" means the two compiled kernels named in
8.12: the one-parameter dense solve for B and C (900 CPU-h together) and a
compiled n2 = 4 slice matcher for A (factor 30). NOTES 8.12's "under 1,000
CPU-h" total omits H4 and H3, which stay in the Python hidden matcher at
6,000 and 1,100 CPU-h; the baseline column below restores them.

| stage | items (8.12) | items after filter (est.) | s per item | CPU-h, current matchers: 8.12 / revised | CPU-h, kernels: baseline / revised |
|---|---|---|---|---|---|
| census (compiled) | 3e7 to 3e8 | same, plus the filter at 3e-5 s per cover | | 50 to 500 / 51 to 503 | same |
| A | 3e7 to 3e8 | 0.9e7 to 1.8e8 | 0.1 | 800 to 8,000 / 250 to 5,000 | 27 to 270 / 8 to 170 |
| B | 2e6 | 2e6 (no filter) | 34 | 19,000 / 19,000 | 900 (B and C) / 900 |
| C | 2.3e6 | 2.3e6 (no filter) | 14 | 9,000 / 9,000 | (in B) |
| H4 | 651,803 | 190,000 to 313,000 independent, plus 25,762 | 33 | 6,000 / 1,980 to 3,100 | 6,000 / 1,980 to 3,100 |
| H3 | 3,330 | 1,424 full, 1,906 hidden-pair class | 1,200; 33 to 1,200 | 1,100 / 490 to 1,100 | same |
| H2 | 6 | 1 full, 5 hidden-pair class | not implemented | | |
| total | | | | 36,000 to 44,000 / 30,800 to 37,700 | 8,100 to 8,800 / 3,400 to 5,800 |

Basis of the ranges: A and H4 scaled by the surviving fractions above; the
H3 hidden-pair class costed at the one-hidden rate (33 s) to the two-hidden
rate (1,200 s); B and C unchanged. With current matchers the filter saves
about 15%, because B and C, which the theorems cannot touch, are 28,000 of
the 36,000 to 44,000 CPU-h. With the two kernels the saving is 35 to 60%,
almost all of it in H4.

## 3. Matcher logic the survivors need, and the filter's cost

Beyond the five items of NOTES 8.12 (three hidden terms, two hidden terms
with a family parameter, kappa = 2 families, the parallel-triple route, the
equal-modulus class in bulk):

1. Valuation bookkeeping. Exact coefficients over Q(i) per cover (Cramer on
   the r x r Gram system, integer verification, v_pi(z) = v_2(|z|^2)); this
   costs 3e-5 s per cover in numpy (26,170 covers classified in 0.7 s), about
   3 CPU-h over 3e8 covers, and belongs in the census kernel, which already
   solves for the coefficients. For B and C the same check runs after the
   family parameter is pinned at the first coordinate point and discards the
   branches with D <= 1 before the joins; unmeasured, and it does not reduce
   the dense solve itself.
2. A hidden same-support block. The 1,906 low-depth H3 items and 5 H2 items
   survive only through two hidden terms with equal support, equal
   valuation, one birth point, and one flat on F_2^7. That is the (b, b)
   cancelling block of stage C moved into the hidden matcher: one block
   with two coefficients, a pair kernel restricted to same-support pairs
   (36,720 states in 307 support classes), and joint translates at every
   later point. It replaces the general two-hidden pair kernel on those
   items and is exactly the class that stalled in 8.7.
3. Level-aware option pruning. At every point y the present level-0 terms
   must again cover evenly (relation (0) restricted to y), so a same-support
   level-0 pair is jointly absent or has X-parts differing by a direction of
   the flat; relation (1) constrains the level-1 translates likewise. These
   are 16-bit F_2 checks on the options before hashing, applicable where the
   levels are known (A, the merged part of C, independent H4 bases, B after
   pinning). Saving unmeasured; a factor of 2 to 8 on the level-0 option
   pairs, not on the whole solve.
4. The (u,v) skeleton veto (identity lift of the pair (1285, 21746)) is
   free and negligible.
5. Optional: the rho_2(delta_{7,2} + 1_{A \ Q}) <= 3 check of the pair
   reduction once a skeleton fixes the two level-0 terms (80% of survivors
   have such a pair, and 79% of survivors have D = 2). It needs the SAT encoding
   of Note 08c per (A, Q), seconds each, memoized; worth it only if the
   distinct (A, Q) per item are few, which has not been measured.

## 4. Verdict

The theorems cut A by 40 to 70% and the independent part of H4 by 50 to 70%,
leave B and C untouched, and reduce the H3 and H2 low-depth items to a
restricted class. With current matchers the exclusion stays at 30,800 to
37,700 CPU-h, 80 to 100 days on 16 vCPUs. With the two kernels of 8.12 it is
3,400 to 5,800 CPU-h, 9 to 15 days: not under a week. Under a week (2,700
CPU-h) needs a third compiled path, the one-hidden-term birth for H4 (which
at a factor 30 brings H4 to 70 to 100 CPU-h and the total to 1,500 to 2,800
CPU-h, 4 to 7 days), plus the hidden same-support block for the 1,911
restricted H3 and H2 items and a three-hidden route for the one surviving
H2 base. Before any launch the rates should be re-measured on filter
survivors, since they are enriched in the Pauli-related and same-support
classes that produced every timeout of the rank-4 run.
