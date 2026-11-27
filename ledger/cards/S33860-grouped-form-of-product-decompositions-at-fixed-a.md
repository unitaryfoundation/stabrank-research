---
id: S33860
aliases: [S33860]
kind: proposition
title: grouped form of product decompositions at fixed a - at most N_(a-1) rows in a subspace through W_b of bounded dimension, and for generic rows the R-span structure equals hyperplane counting on L
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33590]
related: [S33440, S33593, S33740, S33741, S33596, S33861]
proofs: [attacks/round52-first-rungs/41-product-milestone.md]
referees: [attacks/round52-first-rungs/49-referee-41.md]
superseded_by:
tags: [W-state, product-class, structure, two-sided]
lean:
statement_sha: b09d6682a02c0e8e
---

## Statement

Let $T=\{c_ju_j\otimes v_j\}$ be a decomposition of $W_a\otimes W_b$ into products of stabilizer states, $\lambda_1,\dots,\lambda_p$ its distinct $L$-factors up to scalars, $r_k=\sum_{j:u_j\propto\lambda_k}c_j\frac{u_j}{\lambda_k}v_j$, $\Lambda:\mathbb C^p\to(\mathbb C^2)^{\otimes a}$, $e_k\mapsto\lambda_k$, and $K=\ker\Lambda$. Then: (a) $\sum_k\lambda_k\otimes r_k=W_a\otimes W_b$, and $P_0(a,b)=\min\sum_k\chi(r_k)$ over all such identities with distinct stabilizer states $\lambda_k$; one may take $p\le N_{a-1}=2^{a-1}\prod_{i=1}^{a-1}(2^i+1)$. (b) There are $\alpha'\in\mathbb C^p$ with $\Lambda\alpha'=W_a$, vectors $\kappa_1,\dots,\kappa_q\in K$ and vectors $\sigma_1,\dots,\sigma_q$ with $W_b,\sigma_1,\dots,\sigma_q$ linearly independent, such that $r_k=\alpha'_kW_b+\sum_m(\kappa_m)_k\sigma_m$ for every $k$; so all $r_k$ lie in a subspace containing $W_b$ of dimension $q+1\le p$. (c) For $S\subseteq[p]$: if a functional $\theta$ has $\theta(W_a)=1$ and $\theta(\lambda_k)=0$ for all $k\notin S$, then $W_b\in\operatorname{span}\{r_k:k\in S\}$; if $\kappa_1,\dots,\kappa_q$ span $K$, the converse holds.

## Description

Line 41, Proposition 1. At fixed $a$ a product decomposition is a bounded configuration: boundedly many grouped rows in a subspace through $W_b$ of bounded dimension. Large $b$ enters only through the ranks $\chi(r_k)$ of vectors in that subspace. Part (c) says that for generic rows the $R$-side span structure is the Gale dual of hyperplane counting on $L$, so it carries no extra information. This is the basis of the barrier [[S33861]]. Non-generic rows can be stronger. An example at $a=3$ is the rows $(\frac14W_b,\frac34W_b,\frac12W_b)$ for $(u,w,|111\rangle)$, but such rows are wasteful. Example of (b): for the factors $\{u,w,|111\rangle\}$ the rows are $\frac12(W_b+Y),\frac12(W_b-Y),-Y$, so the cost of this configuration is $\min_Y[\chi(W_b+Y)+\chi(W_b-Y)+\chi(Y)]$. The block decomposition of [[S0319]] is of this form.

## Evidence

`attacks/round52-first-rungs/41-product-milestone.md`, Section 1.1 (Proposition 1 and proof).

## History

- 2026-11-22 created in round 52 (wave 4) by line 41; unrefereed.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/49-referee-41.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
