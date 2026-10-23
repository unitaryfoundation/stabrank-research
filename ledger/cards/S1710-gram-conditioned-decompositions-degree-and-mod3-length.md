---
id: S1710
aliases: [S1710]
kind: proposition
title: "Gram-conditioned decompositions - extent <= r/lambda_min, so deg_eps = O(sqrt(r/lambda) log); MOD_3 needs r >= lambda delta (8 - 4 sqrt 3)^n"
status: refereed
priority: high
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S1700, S1702]
assumes: []
concludes: []
related: [S0340, S1421, S1425, S1703, S1704, S1420, S2300, S2301, S2304]
proofs: [attacks/round30-structure/05-approx-degree-linear.md]
referees: [attacks/round30-structure/11-referee-05.md]
superseded_by: 
tags: [gram, conditioning, approximate-degree, MOD3, extent, round30]
lean:
statement_sha: e1acaa51dca22610
---

## Statement

Let $f:\mathbb F_2^n\to\{0,1\}$ equal $\sum_{i\le r}c_i\hat s_i$ with $\hat s_i$ linearly independent normalised stabilizer states, and let $\lambda>0$ be the least eigenvalue of the Gram matrix $(\langle\hat s_i,\hat s_j\rangle)_{i,j\le r}$; let $\delta=|f^{-1}(1)|2^{-n}$. Then (i) $\sum_i|c_i|\le\sqrt{r/\lambda}\,\|f\|_2$, so with the measure-weighted mass of [[S1700]] $L_\mu\le\sqrt{r\delta/\lambda}$, and for $\epsilon\in(0,\frac12)$ the bound of [[S1700]] holds with $L_\mu$ replaced by $\sqrt{r/\lambda}$; (ii) if $f=\mathbf 1_{\{|x|\equiv j\ (3)\}}$ then $r\ge\lambda\,\delta\,(8-4\sqrt3)^n$.

## Description

(i): $\|f\|_2^2=c^*Gc\ge\lambda\|c\|_2^2$ and Cauchy-Schwarz; in unnormalised terms $L_\mu=2^{-n/2}\sum|c_i|$. (ii): (i) with the exponential mass bound $L_\mu\ge\delta(\sqrt6-\sqrt2)^n$ of [[S1702]]. Readings: decompositions with $\lambda\ge c\,r^{-\beta'}$ obey $\deg_\epsilon\le C_\epsilon r^{(1+\beta')/2+o(1)}$, a proved exponent $\beta=\frac{1+\beta'}2$ for this class against $1+o(1)$ of [[S1421]] (orthogonal decompositions, e.g. disjoint supports: $\beta=\frac12$), never below $\frac12$, so never the $\frac14$ of [[S1425]]; and a polynomially conditioned decomposition of MOD$_3$ is exponentially long, so a Gram-conditioning hypothesis on some rank-attaining decomposition of $t_{3,0}$ (the analogue of the criterion in [[S0340]], which for Dicke layers gives only $n^{k/(1+\beta)}$) would give $\chi(T^{\otimes m})=2^{\Omega(m)}$ via [[S1420]]. It is the special case $\gamma=\frac{1+\beta'}2$ of [[S1703]] and [[S1704]].

## Evidence

`attacks/round30-structure/05-approx-degree-linear.md` Section 1.5, Proposition 1.7.

## History

- 2026-10-10 created in round 30 by route 05.
- 2026-10-10 refereed Correct by round 30 route 11 (`attacks/round30-structure/11-referee-05.md` Section 9): $c^*Gc\ge\lambda\|c\|^2$, Cauchy-Schwarz, the unnormalised form $L_\mu=2^{-n/2}\sum|c_i|$, the substitution into [[S1700]] (monotone there since $\sqrt{r/\lambda}\ge1$) and (ii) with constant $8-4\sqrt3=1/F$ re-derived. Status set to refereed.
