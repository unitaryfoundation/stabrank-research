---
id: S35352
aliases: [S35352]
kind: question
title: PG_k below k/2 - is there a layer k >= 3 and beta < k/2 with chi(g) >= c |supp g|^(1/beta) for every vector g supported on the weight-k layer?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S35340]
assumes: []
concludes: []
related: [S35211, S0622, S35342, S35347, S0351]
proofs: []
referees: []
superseded_by:
tags: [Dicke, support-rank, ladder, open, general-k, goal-chain]
lean:
statement_sha: bcfa1fdae156c91f
---

## Statement

Are there an integer $k\ge3$, a real $\beta<\frac k2$ and $C$ such that every nonzero $g\in\mathbb C^{2^n}$ (any $n$) supported on $\{x:|x|=k\}$, with arbitrary coefficients, satisfies $|\mathrm{supp}\,g|\le C\chi(g)^\beta$?

## Description

The layer-free support form of the goal. At $k=3$ it is equivalent to [[S35211]] by the support form [[S35341]] ($N_3(K)\le S_3(2K)$). The projection-separation rung gives $\beta=k$ at every layer ([[S35342]]), so the target is half of it. A yes gives [[S0622]] and the goal ([[S35353]]). By monotonicity $S_2\le S_k$, a yes at $k\le4$ also gives [[S35347]] and the milestone [[S1125]] ($\chi(D^n_2)\ge n^{4/k+\epsilon}$, superlinear iff $k\le4$). At $k\ge5$ a yes with $2\le\beta<\frac k2$ is consistent with $\chi(D^n_2)=O(n)$: the target exponent grows like $\frac k2$, while no construction pushes $\beta_k$ above $1$ and tensor products cannot ([[S35345]]). Generic upward transfers between layers lose one power of $K$ ([[S35357]], [[S35358]]).

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.4 (R4, Readings 1-3).

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md` **partial**: k-partite degree bucketing plus Theorem CC proves S_k(K) <= K^(k/e_k + o(1)) with k/e_k -> (3/4)k ([[S40443]]), while [[S40524]] caps the induction at k/(2 - 2^(1-k)) > k/2 even at lambda = 0.

## History

- 2026-11-22 created in round 53 by line 04.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
