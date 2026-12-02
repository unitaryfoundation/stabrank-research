---
id: S42007
aliases: [S42007]
kind: question
title: Q - can a symmetric degree-k rank method certify stabilizer rank 3 - is R_k / C_k^sym ever above k + 1 for a linear map on Sym^k
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42005-bilinear-rank-methods
uses: [S0001]
assumes: []
concludes: []
related: [S42006, S42002, S42005]
proofs: []
referees: []
superseded_by:
tags: [flattening, certificate, barrier, open]
lean:
statement_sha: 5b85b1beb35ffe64
---

## Statement

Let $N=2^n$ and $k\ge2$. For a linear map $\Phi:\mathrm{Sym}^k(\mathbb C^N)\to\mathbb C^{a\times b}$ put $R_k(\Phi)=\max_\psi\mathrm{rank}\,\Phi(\psi^{\otimes k})$ and let $C_k^{\vee}(\Phi)$ be the largest rank of $\Phi$ on a symmetrised product $s_1\vee\dots\vee s_k$ of $n$-qubit stabilizer states. Are there $n$, $k$ and $\Phi$ with
$$R_k(\Phi)\ >\ (k+1)\,C_k^{\vee}(\Phi)\ ?$$

## Description

What it asks. If $\psi=\sum_{j\le r}c_js_j$ then $\psi^{\otimes k}$ is a combination of the $\binom{r+k-1}{k}$ symmetrised products of the $s_j$, so $\binom{r+k-1}{k}\ge R_k/C_k^\vee$. At $r=2$ the left side is $k+1$. So a ratio above $k+1$ is exactly what a symmetric rank method of degree $k$ needs in order to certify $\chi(\psi)\ge3$ for some $\psi$.

Where it stands. [[S42006]], applied to $\Phi$ composed with the symmetriser, gives $R_k<2^kC_k^\vee$. Since $k+1<2^k$ this leaves a window, and it is the only form of the degree-$k$ idea that [[S42006]] does not close. Even if the window is real, such a method certifies rank at most about $k+1$, so a bound growing with $n$ needs degree growing at least as fast.

Reported in the notes of the round, not refereed: no such map exists at $k=2$ for $n\le2$, nor at $n=1$ for any $k$; at $k=2$ a positive answer needs the degree-one supremum of [[S42002]] to exceed $\sqrt3$, which is not known for any $n$ (it lies between $3N/(2N+1)$ and $2N/(N+1)$); symmetric diagonal maps at $n=1$ and $k=2$ have ratio exactly $\frac97$. First open cases: $k=2$, $n\ge3$; and $n=2$, $k\ge3$.

Why it is kept. It is low priority for the goals: a positive answer gives constant-size certificates, not growth. It is recorded so that the next reader of [[S42006]] does not mistake the ordered count for the whole story.

## Evidence

`attacks/auto-S42005-bilinear-rank-methods/01-barrier.md`, Sections 4 to 6, and `attacks/auto-S42005-bilinear-rank-methods/02-construction.md`, Part 4 and the list of open points.

## Attempts

- 2026-12-02 `attacks/auto-S42007-symmetric-rank-methods/01-bound.md` **stalled**: averaging over vectors in stabilizer 2-planes with second moments of $\mathrm{tr}\,G$, $\mathrm{tr}\,G^2$, as in [[S42002]]; the moment quotient is $O(1)$ for a balanced symmetric map with $R_2=C_2^\vee=N$ whatever the design order, no 2-design is supported on decomposables $u\vee v$ for $N\ge4$, and a "plane lemma" is false once $k$ exceeds the number of stabilizer lines (open for fixed $k$, large $n$).
- 2026-12-02 `attacks/auto-S42007-symmetric-rank-methods/01-bound.md` **stalled**: symmetric slot iteration, feeding the [[S42006]] tuple into a span bound, induction on $n$ through Pauli code spaces, Clifford twirl to covariant maps; none gives an inequality better than $\rho_1^k$. Proved on the way (unrefereed): $\rho^\vee_{j+l}\le\rho^\vee_j\rho^\vee_l$, monotonicity in $n$, $C_k^\vee\ge\min(R_k,3)$, symmetric diagonal maps at $k=2$ below $\frac72$ for all $n$; $n=2$, $k=3$ is a near miss ($4.096$ against $4$).
- 2026-12-02 `attacks/auto-S42007-symmetric-rank-methods/02-construct.md` **stalled**: constructions; $GL_N$-equivariant flattenings (catalecticant, Koszul, Young) have $C_k^\vee\ge R_k$ by orbit closure; the Clifford-commutant flattening at $k=4$ has $R_4=C_4^\vee=N(N+1)/2$; symmetric diagonal maps have ratio at most $(1-z^*)^{-k}$; induced $\mathrm{Sym}^k\Lambda$ and symmetrised tensor powers fill the output on distinct factors; forms vanishing on all stabilizer lines break at multisets with three distinct states.
- 2026-12-02 `attacks/auto-S42007-symmetric-rank-methods/README.md` **stalled**: not an attack on the uniform count itself: the pattern-refined certificate [[S42200]] (forms of low degree along stabilizer directions) has no constant ceiling ([[S42204]]), so the open question here matters only for uniform-count methods.

## History

- 2026-12-02 stated by the autonomous agent (run 14), from the open points of the two agents' notes.
- 2026-12-02 attacked by agent E (pull request 19), not settled; Attempts above.
