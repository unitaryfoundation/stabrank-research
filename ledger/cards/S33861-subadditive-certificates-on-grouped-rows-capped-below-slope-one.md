---
id: S33861
aliases: [S33861]
kind: proposition
title: barrier - subadditive certificates on the grouped rows of a product decomposition (chi(W_b) = B, subadditivity, linear algebra on both sides) certify less than 2^a/(2^(a-1)+1) ceil(b/2) < 2 ceil(b/2) on the uniform configuration
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33440, S33860]
related: [S33373, S33596, S33741, S33740, S33862]
proofs: [attacks/round52-first-rungs/41-product-milestone.md]
referees: [attacks/round52-first-rungs/49-referee-41.md]
superseded_by:
tags: [W-state, barrier, product-class, two-sided]
lean:
statement_sha: 1c695d185d69c06c
---

## Statement

For an identity $\sum_{k\le p}\lambda_k\otimes r_k=W_a\otimes W_b$ as in [[S33860]], let $\mathrm{LP}$ be the least $\sum_kx_k$ over $x\in\mathbb R^p_{\ge0}$ with $\sum_{k\in S}x_k\ge\lceil b/2\rceil$ for every $S$ such that $W_b\in\operatorname{span}\{r_k:k\in S\}$. Then $\sum_k\chi(r_k)\ge\mathrm{LP}$. If $\lambda_1,\dots,\lambda_p$ are all $N_{a-1}$ stabilizer states (up to scalars) of the $(-1)$-eigenspace of $Z^{\otimes a}$, and the rows are $r_k=\alpha'_kW_b+\sum_m(\kappa_m)_k\sigma_m$ with $(\kappa_m)$ a basis of $\ker\Lambda$ and $W_b,\sigma_1,\sigma_2,\dots$ linearly independent ($2^{b-1}>N_{a-1}$), then the identity holds and $\mathrm{LP}\le\frac{2^a}{2^{a-1}+1}\lceil b/2\rceil<2\lceil b/2\rceil$.

## Description

Line 41, Corollary 2. It extends the cap of [[S33440]] (2) from $L$-contractions to the span structure of the grouped $R$-rows. By [[S33860]] (c) the two coincide for generic rows. So no lower bound that uses only $\chi(W_b)=\lceil b/2\rceil$, subadditivity of $\chi$ and the linear algebra of the identity on either side can certify $\lambda_0(a)\ge1$ ([[S33596]]).

What escapes the barrier:
- the actual ranks of vectors in the bounded-dimensional row space beyond subadditivity;
- the individual $R$-factors, through batch peels in the precise form [[S33741]] or hyperplane counting on $R$ ([[S33862]]).

Proof: by [[S33860]] (c) the constraints are $\sum_{k:\theta(\lambda_k)\ne0}x_k\ge\lceil b/2\rceil$ for $\theta(W_a)\ne0$. By [[S33440]] (2) each such $\theta$ is nonzero on at least $\frac{(2^{a-1}+1)N_{a-1}}{2^a}$ of the $\lambda_k$, so a constant $x$ is feasible.

## Evidence

`attacks/round52-first-rungs/41-product-milestone.md`, Section 1.1 (Corollary 2 and proof).

## History

- 2026-11-22 created in round 52 (wave 4) by line 41; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/49-referee-41.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
