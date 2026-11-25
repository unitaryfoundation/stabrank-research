---
id: S35347
aliases: [S35347]
kind: question
title: PG_2 - is there beta < 2 with chi(g) >= c |supp g|^(1/beta) for every vector g supported on the weight-2 layer (S_2(K) <= C K^beta)?
status: deprecated
priority: high
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S35340]
assumes: []
concludes: []
related: [S1125, S35211, S35341, S35342, S32940, S0311, S40442]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: [attacks/round62-dicke-beyond-32-25/04-referee-02.md]
superseded_by: S40442
tags: [Dicke, second-layer, support-rank, ladder, open]
lean:
statement_sha: 02622f9b2e087900
---

## Statement

Are there $\beta<2$ and $C$ such that every nonzero $g\in\mathbb C^{2^n}$ (any $n$) supported on $\{x:|x|=2\}$, with arbitrary coefficients, satisfies $|\mathrm{supp}\,g|\le C\chi(g)^\beta$? Equivalently ([[S35341]]): is $N_2(K)\le C'K^\beta$, where $N_2(K)$ is the largest number of weight-$2$ points where a combination of at most $K$ stabilizer states vanishing on the weights $6,10,14,\dots$ is nonzero?

## Description

The first rung of the support ladder above the exact layer 1 ($S_1(K)=2K$, [[S35346]]). The projection-separation rung gives $\beta=2$: $S_2(K)\le3K(K+1)$ ([[S35342]]), the support form of the linear bound on $\chi(D^n_2)$; any $\beta<2$ is a saving over it. A yes gives the milestone [[S1125]] ([[S35350]]); $\beta=1$ is [[S35348]] and gives [[S0338]]. [[S35211]] implies a yes with the same $\beta<\frac32$ ([[S35349]]), so S35211 is at least as hard. A family with $\chi(D^n_2)\le Cn$ would give $\beta_2\ge2$ and a no. Wall: Schmidt-rank-4 terms of high dimension ([[S32940]]); in support language, decompositions with many terms spread over many cover coordinates (activity, [[S35354]], [[S35355]]). Test vectors: $W_a\otimes W_b$ (support $ab$, rank $\le\lceil\frac a2\rceil\lceil\frac b2\rceil$), $D^n_2$.

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Sections 1.1, 1.4, 2.

Positively settled in Round 62 by [[S40442]] (`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, refereed in `attacks/round62-dicke-beyond-32-25/04-referee-02.md`): $S_2(K) \le K^{5/3 + o(1)}$ (NORM-BASED), proving $\beta_2 \le 5/3 < 2$.

## History

- 2026-11-22 created in round 53 by line 04. Proposed priority high (coordinator to confirm): the support form of the round-53 first rung, with a chain to the milestone S1125.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-25 positively settled in round 62 by [[S40442]] (`04-referee-02.md`); deprecated in favour of S40442.
