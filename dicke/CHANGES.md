# Refined Dicke paper: what changed from the 50-page merged draft

Written 2026-09-25. Private, embargoed. Source of record for the merged
draft: `research/private_dicke/paper/main.tex` on the private stabrank
branch (50 pages, 11 sections). This directory holds the refined version:
`main.tex`, `refs.bib`, `main.pdf` (29 pages: 22 pages of main text through
the library section and acknowledgments, one page of references, Appendix A
on pages 24 to 26, Appendix B on pages 26 to 29).

## Narrative

The introduction was rewritten around one line: the rank of the magic
state is the question, it resists direct attack, and the Dicke layers are
a graded model of it. The W layer is solved (projection-separation, the
companion paper); the second layer is the first case where that induction
stops, and the paper says exactly why (Section 7.3); the middle layer is at
least as hard as the magic state, for lower bounds up to a factor m + 1
and for upper bounds outright, which the introduction states plainly.

One deviation from the brief, on the mathematics. The brief asked to say
that the exponent of the middle layer equals the exponent of the hardest
single-qubit product state. What the two inequalities give is a sandwich,
not an equality: with the growth rate of chi(D(2m,m)) measured per m,
c_sym <= rate <= 2 c_sym (Theorem 16), where the lower bound comes from
S(m) <= (m+1) chi(D(2m,m)) and the upper from chi(D(2m,m)) <= S(2m).
Measured per qubit the window is [c_sym/2, c_sym]. The claim that any
exponent below 0.3963 for the middle layer improves the record for T is
correct only in the per-m normalization, and the paper states it that
way. Closing the factor of two is listed as an open problem.

## Kept (with full proofs)

Preliminaries; the structure lemma for permutation-symmetric stabilizer
states with the 18 states and the GHZ-type states listed separately; the
span criterion, the two-term construction, and the block bound; the
non-stabilizer bound; the linear bound chi(D(n,k)) >= ceil((n-k+1)/2); the
slice lemma and slice monotonicity; the spanning number, spanning equals
the largest rank in a subspace, the transcendental-z statement, S(m) = m+1
for m <= 5 (attributed to Bravyi et al. 2019, with the new proof through
the span criterion) and S(6) = 8; the middle-layer inequality; the exact
table for n <= 8 with uniqueness of the minimal decompositions of D(5,2),
D(6,2), D(7,3), and D(8,4) and chi(D(7,2)) >= 4; the tiling constant c*,
its graph reformulation, the 16-edge tile giving c* <= 3/32 (the lower
bound chi(G) = 3 now proved by a one-line W restriction rather than the
rank-2 tile classification), the bipartite restriction and the sandwich
c**/4 <= c* <= c**/2, the W_3 tensor W_3 identity; the projection-
separation lemma; the loss principle and the exponent formula. Both
placeholders of the merged draft that the kept sections touch remain
marked in red: the (7,2) rank-4 exclusion (running) and the spanning sets
for 7 <= m <= 14 including S(13) <= 54.

## Cut, to a possible second paper

Fidelity (Section 8 of the merged draft: layer fidelity, rho_k bounds,
the radius-k ball theorem, the small-fidelity table), tiles and layer
constants (Section 9 apart from the second-layer subsection: rank-1 and
rank-2 tile classification with the hull and level-set lemmas, the 36-edge
tile, hypergraph efficiency, the layer constants c*_k, the small-tile
remark and its placeholder, the gamma(a,b) placeholder, the joint-invariance
bound), approximate rank and the transfer principle (Section 10), the
extent proposition and the LIMDD comparison table (Section 6), the
rationality bound with the generic-weight corollary and the stabilizer
function complexity bound (Section 4.4), the W-chain and reality remarks of
the exact section, the rigidity corollary and the scope remark of the
spanning section. Nothing kept depends on any of these.

## Rewritten or moved

Abstract and introduction (new), with the prior-work paragraph from the
literature pass (LIMDD heuristics, de Silva et al. extents, stabilizer
Renyi entropy of W and Dicke states, attribution of the spanning number
and of S(m) = m+1 for m <= 5); Section 7.3 (new): the overlap lemma, the
weight-2 induction giving floor((n+1)/3), and the exponent principle,
replacing the merged draft's projection-method subsection; the slice lemma
proof of item 2 shortened through the X-part projection of the Lagrangian;
the symmetry-reduction lemmas and the descriptions of the exact
computations moved to Appendix B so that Section 6 holds only the theorem,
the table, and the (7,2) lower bound; the library section reduced to one
result-to-artifact table with no hashes or timings; the appendix of
decompositions compacted with the W states in one subsection. Two entries
were added to `refs.bib` (surnames only; first names and one title are to
be checked against arXiv before circulation); the rest of `refs.bib` is the
merged draft's file verbatim.
