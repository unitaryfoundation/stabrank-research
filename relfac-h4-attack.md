# relfac-h4-attack: plan for finishing (H₄): frank₃(F₄) ≥ 5

Status 2026-08-04, opened after the staircase program resolved r(5) =
r(6) = 6 and r(7) ≤ 8 (linear r(n) caps that route; RELFAC and r_der
are the live candidates for superlinear growth).

## Goal

Close the three open cases of (H₄) from campaign-registry.md §B:
(i-b) rank-exactly-2 cell, (iii) r = 2, (iv) r = 3. Registry
prescription: attack (i-b) first via the finite μ₄ affine-line
classification plus the Pair-Lemma endgame; (iii) is Pair-Lemma
friendly; (iv) needs cross-coordinate linkage.

## What exists (all in campaign-registry.md summaries)

- Exact values frank₃(F₁..F₃) = 2, 3, 4 (multiply verified; VERIFY-F3
  independent re-proof confirmed).
- Cases (ii) and (i-a) (any rank-1 cell) proved impossible.
- Tools quoted by name: Shape Lemma (cell rows are (1, x, y, σxy) up
  to scaling); Pair Lemma (no 2-term ℚ(i)-combination vanishes on O
  with κ(1, i, i, i) on E); RELFAC factorization (relations factor as
  Π(t_j ± i)·linear, t_j ∈ {±1}, factors never vanish ⟹ degeneracy);
  linked system (1)-(4) with the same ℚ(i) coefficients across twist;
  no-stall dichotomy G2.

## What is MISSING (reconstruction required)

The full statements and proofs of the Shape and Pair Lemmas, the cell
decomposition that defines cases (i)-(iv), and the linked system live
only in dead agent transcripts, not in the repo. Reconstruction order:

1. Restate the frank₃ problem precisely: F_n(z) = ω₈^{|z|}, dictionary
   of full-support quadratic-phase vectors i^{d·z}(−1)^{q(z)}; a
   decomposition of F₄ into N = 4 dictionary terms must be shown
   impossible (this is (H₄): N = 4 dies ⟹ frank₃(F₄) ≥ 5).
2. Re-derive the ℚ(i)-split: separate each relation over the μ₄ phase
   values; reconstruct what "cell", "rank of a cell", and rows
   (1, x, y, σxy) mean (Shape Lemma) from the n = 3 validated case.
3. Re-prove the Pair Lemma at n = 4 (finite check over μ₄ values is
   expected to suffice; machine-checkable).
4. Enumerate the μ₄ affine lines for the rank-2 cell case and close
   (i-b) by the Pair-Lemma endgame.

A sanctioned machine fallback exists: N = 4 over the finite quadratic
phase dictionary at n = 4 is a finite search (dictionary size at
n = 4: 2^10 quadratic forms × 2^4 linear × μ₈ global phases; a
constraint-propagation search over coefficient ratios in ℚ(i) may be
feasible directly and would decide (H₄) outright, subject to the
usual exact-arithmetic verification of any surviving configuration).
Note frank₃ coefficients range over ℂ, so the machine route must work
with the exact linear-algebra ranks of dictionary subsets (N = 4
terms span F₄ iff a 4-subset of dictionary vectors has F₄ in its
span with full-support-compatible coefficients), not a finite value
grid; the finite part is the dictionary, not the coefficients.

## Machine leverage from the staircase campaign

kill4-style exhaustion is NOT the right tool here (complex field).
The right tool is rank/span computation in exact ℚ(ω₈) arithmetic
over 4-subsets of the n = 4 dictionary: |D₄| ≈ 2^14·small; C(|D₄|, 4)
is too big raw, but F₄ ∈ span{v₁..v₄} forces strong support/phase
constraints; the ℚ(i)-split from step 2 is exactly the pruner. Hybrid
plan: reconstruct enough theory to prune, then machine-sweep the
residue.
