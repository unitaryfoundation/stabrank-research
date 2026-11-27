---
id: S35222
aliases: [S35222]
kind: theorem
title: polynomial support laws - S_2(K) <= 8K^2, S_3(K) <= (256/3) K^3 and S_3(K) <= (32/3) S_2(2K)^(3/2), so the growth exponents satisfy beta_2 <= 2 and beta_3 <= (3/2) beta_2
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S33171, S35221]
assumes: []
concludes: []
related: [S35223, S35225, S35226, S34739, S35211]
proofs: [attacks/round53-pg/01-pg-from-E-structure.md]
referees: [attacks/round53-pg/05-referee-01.md]
superseded_by:
tags: [support-rank, ladder, third-layer, second-layer]
lean:
statement_sha: 18bd1de328d27175
---

## Statement

Let $S_k(K)$ be the largest number of nonzero entries of a nonzero vector supported on $\Lambda_k=\{x\in\mathbb F_2^n:|x|=k\}$ (any $n$) with stabilizer rank at most $K$. For every $K\ge1$: $S_2(K)\le8K^2$, $S_3(K)\le\frac{32}3K\,S_2(K)\le\frac{256}3K^3$, and $S_3(K)\le\frac{32}3S_2(2K)^{3/2}$. In particular, if $S_2(K)\le CK^\beta$ for all $K$, then $S_3(K)\le\frac{32}3C^{3/2}2^{3\beta/2}K^{3\beta/2}$.

## Description

$2|H|=\sum_i|H_i|$, with at most $8K$ vertices and links of size $\le2K$; similarly $3|H|=\sum_i|H_i|$ with $\le32K$ vertices and links $\le S_2(K)$ ([[S35221]], [[S35220]]). The $\frac32$ bound is a Kruskal–Katona step, $|H|\le\frac{\sqrt2}3|\partial_2H|^{3/2}$ for every 3-graph (since $|H_i|\le\min(\frac12d(i)^2,|\partial_2H|)$), combined with $|\partial_2H|\le8S_2(2K)$. In exponents: $\beta_1=1$, $\beta_2\le2$, $\beta_3\le\frac32\beta_2$. The ladder of the round-53 brief adds $\beta_2\le\beta_3$. The exponents $2$ and $3$ are exactly the linear lower bounds for $D^n_2$ and $D^n_3$. Lowering them is equivalent to the dense laws [[S35227]] and [[S35231]]. Since $\beta_2\ge1$, these inequalities alone never give $\beta_3<\frac32$ ([[S35211]]).

## Evidence

`attacks/round53-pg/01-pg-from-E-structure.md`, Section 1.4, Lemma 1.5a and Theorem 1.5.

## History

- 2026-11-22 created in round 53 by line 01.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
