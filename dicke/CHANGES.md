# Status (2026-10-01)

This 35-page draft is the long version and is superseded as the working
paper by `~/Projects/genesis/dicke/paper/main.tex` ("Dicke states as a proxy
for the magic state"), which is built from the vetted note series under
`~/Projects/genesis/dicke/notes/series/` and carries results this file does
not: the converse transfer (every non-stabilizer state on d qubits has the
exponent of T up to constants), the layer constants at every weight, the
additive bound for tensor products of W states, and the W-state rank as a
result of the paper. Edit the results-first paper, not this file, unless a
long version is wanted later.

# Refined Dicke paper: what changed from the 50-page merged draft

Written 2026-09-25. Private, embargoed. Source of record for the merged
draft: `research/private_dicke/paper/main.tex` on the private stabrank
branch (50 pages, 11 sections). This directory holds the refined version:
`main.tex`, `refs.bib`, `main.pdf` (32 pages: 22 pages of main text through
the library section and acknowledgments, one page of references, Appendix A
on pages 24 to 26, Appendix B on pages 26 to 32).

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

## Update of 2026-09-26: the rank-4 exclusion of D(7,2) is certified

The pod run finished (429 batches, 655,139 items over the three-qubit
slice with base D(4,2), 0 hits, 0 undecided, 217 CPU-hours, content digest
bce7d65d494d552b; artifacts on the private-dicke branch at 85ef0d1). The
paper now states chi(D(7,2)) >= 5 (Theorem 19), hence chi(D(8,2)),
chi(D(8,3)), chi(D(9,4)) >= 5 by slice monotonicity: abstract, results
paragraph, certificates paragraph, the remark after the linear bound, the
remark after slice monotonicity, Section 6 (intro, theorem with a summary
proof, table rows (7,2), (8,2), (8,3), the theorem statement, the
paragraph on the heuristic table), Section 7 intro, Problem 30 (now rank 5
against 6), the library table (attested row with the artifact and digest).
The work-in-progress placeholder is removed; the S(13) <= 54 placeholder
stays. Appendix B.3 (new, three pages) gives the exclusion with full
proofs: the slice structure lemma along several qubits, the exclusion of a
term with a coordinate fixed to 1 (16,974,593 residuals), the weight-one
lemma for hidden terms, the symmetry group of order 384 with the diagonal
Clifford corrections, and the proposition describing the five item classes
(626,041 independent covers, 14,109 dependent, 11,653 repeated including
1,681 cancelling-pair orbits, 3,330 three-covers with one hidden term, 6
two-covers with two), the completeness argument for the dependent covers,
the exact matching, the two item classes with their own matcher, and the
certificate checks with the three re-run batches compared on decision
content.

## Update of 2026-09-30: exact transfer to magic-state rank

Integrated the exact postselection proof from
`../../dicke/proofs/exact_dicke_transfer.tex` into the magic-state
connection section. A clean balanced adder tree uses fewer than 8n
Toffolis; exact seven-T implementations and postselected injection give
chi(D(n,k)) <= chi(T^M(n)) <= chi(T^(56n)), with
M(n) = 14(2N - L - 2), L = ceil(log2 n), N = 2^L. The full arithmetic,
workspace cleanup, injection, and rank-monotonicity arguments are in the
paper. This is a prose proof, not a computer-dependent theorem. No
priority claim is made; the separate literature check is pending.

Added the fixed-layer implication, including little-omega(n^2), with no
robustness hypothesis or logarithmic loss. Combined with the existing
middle-layer inequality, the transfer also proves equivalence of
exponential rank growth for the middle layer and magic states. The open
problem about equality of growth rates remains; the claim that the
qualitative equivalence depends on that equality has been removed.

Updated the abstract, introduction, results paragraph, and open problems.
Corrected the introduction's reversed lower-bound inference from the
middle-layer inequality and the abstract's assertion of quadratic
second-layer growth, which is still conjectural. The superquadratic
Dicke lower bound is explicitly open. The conditioning criterion and
W-block reformulation have not been added as lower-bound progress.

## Update of 2026-09-30, later: tightened transfer constant

Section 5.3 now states the exact transfer as chi(D(n,k)) <=
chi(T^(4(n - h(n)))) <= chi(T^(4n - 4)), with h(n) the number of ones in
the binary expansion of n, in place of chi(T^(56n)). The ripple adder
tree with uncomputation and seven-T Toffolis is replaced by three lemmas:
garbage erasure (a postselected X measurement erases any garbage wire, so
nothing is uncomputed), the four-T postselected Toffoli (the Bravyi and
Gosset gadget with one postselection bit), and a carry-save weight
circuit with exactly n - h(n) Toffolis, whose count is the multiplicative
complexity of the Hamming weight (Boyar and Peralta, added to refs.bib).
The corollary now has three items: polynomial and superquadratic
transfer, the exponential equivalence for the middle layer, and
c_T <= c_sym <= 4 c_T with chi(phi^m) <= (m + 1) chi(T^(4m)) for every
single-qubit product state. An attribution remark records what is in
print (the principle in Mehraban and Tahmasbi, the gadget in Bravyi and
Gosset, the overclaim of equality in Bravyi et al. 2019) and what is
new. The abstract and introduction carry the new constant; the proof of
the corollary uses 4 and 8 in place of 56 and 112. Theorem, corollary,
and problem labels are unchanged.
