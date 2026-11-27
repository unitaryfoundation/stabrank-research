---
id: S1360
aliases: [S1360]
kind: proposition
title: Gram-Smith budget - 2^l(B) divides det G = sum_X N(det S[X]); l(B) + log2 #X + log2(1/det Ghat) <= sum_l d_l
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S4180]
assumes: []
concludes: []
related: [S0101, S0340, S0348, S1365]
proofs: [attacks/round29-depth/38-hybrid-archimedean.md]
referees: [attacks/round29-depth/39-referee-38.md]
superseded_by:
tags: [exact, 2-adic, archimedean, gram, smith-normal-form, round29]
lean:
statement_sha: 0a2492a0b920d2c3
---

## Statement

Let $V\subseteq\mathbb Q(i)^{2^n}$ be stabilizer-spanned of dimension $M$, $B=(\tau_l\mathbf 1_{A_l})_{l\le M}$ a stabilizer basis, $d_l=\dim A_l$, $S$ its coordinate matrix, $G=S^*S$, $\hat G=\Delta^{-1/2}G\Delta^{-1/2}$ with $\Delta=\mathrm{diag}(2^{d_l})$, $\mathcal X$ the set of $M$-subsets $X$ of $\mathbb F_2^n$ with $\det S[X]\ne0$, and $\ell(B)=\log_2|L_V/L_B|$ (sum of the elementary divisors of $L_V/L_B$ over $\mathbb Z[i]_{(1+i)}$). Then $\det G=\sum_{X\in\mathcal X}|\det S[X]|^2$ is a positive integer divisible by $2^{\ell(B)}$, $2^{\ell(B)}|\mathcal X|\le\det G\le2^{\sum_ld_l}$, and
$$e^{\min}(V,t)\le a_{\max}(V)\le\ell(V)\le\ell(B)\le\sum_ld_l-\log_2|\mathcal X|-\log_2\frac1{\det\hat G},\qquad\ell(B)\le\min_{X\in\mathcal X}\sum_l\log_2|A_l\cap X|$$
for every $t\in L_V$.

## Description

Cauchy-Binet plus the fact that for $z\in\mathbb Z[i]\setminus0$ the norm $|z|^2$ is an integer with $2$-adic valuation $v_{1+i}(z)$ (the prime over $2$ is ramified and fixed by conjugation), so $|z|^2\ge2^{v(z)}$; $\ell(B)=\min_Xv(\det S[X])$ is the $M$-th determinantal divisor (Smith form over the DVR). Hadamard for $G$ gives the upper bound; column Hadamard on $S[X]$ gives the second display, the transpose of the row bound of [[S0103]]. Reading: $2$-adic depth plus archimedean degeneracy (in determinant) is bounded by the total piece dimension; deep Smith forms force $\det\hat G$ up. Sharp: $B_1^{\otimes n}$, $B_1=\{\mathbf e_0,\mathbf e_0+\mathbf e_1\}$ ($\ell=0$, $\det G=1$) and the Pauli-$Z$ basis $\{Z^z\mathbf 1\}$ ($\ell(B)=n2^n=\sum d_l$, $\hat G=I$) give equality; for square $S$, $\det G=2^{\ell(B)}\mathrm{Odd}(\det S)$ (product formula), equality iff $\det S\in\mu_4(1+i)^{\mathbb Z}$. The only consequence for $\lambda_{\min}$ is $\lambda_{\min}(\hat G)\ge\det\hat G\,M^{1-M}$, exponentially weak; see [[S1365]].

## Evidence

`attacks/round29-depth/38-hybrid-archimedean.md` Proposition 2.1, 2.2. Exact checks (all clauses asserted on random independent subsets of the $1080$ three-qubit stabilizer vectors): `uv run --with numpy python scripts/r29_38_gram.py gram 3 4 300` and `uv run --with numpy python scripts/r29_38_gram.py gram 3 6 150`.

## History

- 2026-10-10 created in round 29 by route 38.
- 2026-10-10 refereed Correct by round 29 route 39 (`attacks/round29-depth/39-referee-38.md` §S1360: Cauchy-Binet, $v_2(N z)=v_{1+i}(z)$, $\ell(B)=\min_Xv(\det S[X])$ as the $M$-th determinantal divisor over the DVR (per-basis form of [[S0103]], minimum attained at a lattice-maximal basis by [[S0101]]), both Hadamard bounds, sharpness at $B_1^{\otimes n}$ ($n\le6$) and the Pauli-$Z$ basis ($n\le3$) re-checked exactly with `scripts/r29_39_gram.py`; route 38's script assertions re-run). Status set to refereed.
- 2026-10-30 Edge S0103 re-pointed to S4180: the chain $e^{\min}\le a_{\max}\le\ell(V)$ stands, and the minimum runs over the nonsingular set $\mathcal X$; see attacks/round36-referee/Y2-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
