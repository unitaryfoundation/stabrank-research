# Claim: SA_T (S41673) for spans made of far clusters, in every dimension

Agent D, 2026-12-02 (run 10). Card ids reserved: S42860 to S42899.

## Card and link to the goals

S41673 (question SA_T, live): is $\mathrm{cap}_W(T^{\otimes n})\le F^n\dim W$ for every
stabilizer span $W$? Refereed one-hop chains: S41671 to S41800 and S41812 to S41810. Even a
polynomial form $\mathrm{cap}_W\le(\dim W)^CF^n$ would give exponential approximate rank via
S41671, so every general-dimension form is worth carding.

## Why this card, what is new

Known: SA_T in dimension 2 (S41819), when $\dim W\ge\xi^D$ (S42041), for some product and
block-product spans (S42043, S42045), and for delimited 3-dimensional cases (S42042; S42740 to
S42742 in PR 77, not yet merged). Nothing covers spans of arbitrary dimension that are not
close to a single code. Stabilizer codes are cheap: a code of dimension $2^D$ captures at most
$\xi^DF^n$, with $\xi=1/F\approx1.17<2$. Far-apart pieces should therefore add up.

## Method

1. A cluster bound. Let $W\subseteq C_1+\dots+C_r$ with $C_j$ stabilizer codes and
   $\mathrm{cap}_{C_j}\le a_jF^n$. Let $\eta_{ij}=\|P_{C_i}P_{C_j}\|$, and let $\lambda$ be the
   least eigenvalue of the matrix $I-(\eta_{ij})_{i\ne j}$. Then
   $\mathrm{cap}_W\le(\sum_ja_j)F^n/\lambda$ (NORM-BASED).
2. A closed form $\eta_{ij}^2\in\{0,2^{-(r_i-\mathrm{rank}\,H_{ij})}\}$ for stabilizer codes,
   where $H_{ij}$ is the subgroup of $G_i$ that commutes with $G_j$.
3. Corollaries:
   - SA_T in any dimension $d$ when the spanning stabilizer states are pairwise at distance
     $m\ge2\log_2(d-1)+c$, with the top states counted;
   - SA_T for unions of pairwise far codes, each filling $\xi^{D_j}$ (extends S42041).
4. A fresh referee.

## Log

- 2026-12-02: claim opened (PR 85).
- 2026-12-02: proofs written in `01-far-clusters.md`: Theorem A (cluster bound), Lemma B
  (overlap of two stabilizer codes), Theorem C (SA_T survives far sums with slack),
  Corollary D (pairwise far stabilizer states, any $d$), Corollary E (far stabilizer codes).
  Carded as S42860 (A), S42861 (B), S42862 (C and E) and S42863 (D). Fresh referee
  started: `02-referee-S42860-S42863.md`.
- Next: what this does not reach is dense spans whose pairs sit at distance about
  $2\log_2d$ or less. A sharper Gram bound would be needed there, using that stabilizer
  overlaps come with phases in $\{\pm1,\pm i\}$ and support structure. Not started.
