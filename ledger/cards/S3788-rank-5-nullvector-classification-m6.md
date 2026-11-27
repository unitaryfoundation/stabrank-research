---
id: S3788
aliases: [S3788]
kind: proposition
title: Classification of primitive nullvectors of rank-5 sign sets at M=6
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: []
assumes: []
concludes: []
related: [S2463, S3789, S3791]
proofs: [attacks/round35-repair/W2-A-note.md#sec-7]
referees: [attacks/round36-referee/referee-N16.md]
superseded_by:
tags: [round35, single-flat, m6, nullspace-classification]
lean:
statement_sha: 0555a87409109ab2
---

## Statement

For $w\in\mathbb Z^6$ let $Q_w=\{v\in\{1\}\times\{\pm1\}^5:v\cdot w=0\}$. There are exactly $625$ primitive $w$, up to sign, with $(1,\dots,1)\in Q_w$ and $\mathrm{rank}\,Q_w=5$. Sorted by $(|w_1|,\dots,|w_6|)$ they fall into $7$ profiles:

| profile | vectors | $|Q_w|$ |
|---|---|---|
| $(0,0,0,0,1,1)$ | $15$ | $16$ |
| $(0,0,1,1,1,1)$ | $45$ | $12$ |
| $(0,1,1,1,1,2)$ | $120$ | $8$ |
| $(1,1,1,1,1,1)$ | $10$ | $10$ |
| $(1,1,1,1,2,2)$ | $105$ | $7$ |
| $(1,1,1,1,1,3)$ | $30$ | $5$ |
| $(1,1,1,2,2,3)$ | $300$ | $5$ |

## Description

Successor of S2463(1). What was wrong with the root: the listed sizes $90,90,32,360$ and $|Q_w|=10,8$ are false and sum to $642$, not $625$ (R02). The total $625$ and the seven profiles were right. The profiles $(1,1,1,1,2,2)$ and $(1,1,1,2,2,3)$ each split into two $\mathrm{Sym}_6$-orbits, so there are 9 orbits.

The note gives a hand proof, independent of `scripts/r31_09_mu4_M6_nullspaces.py`: Cramer and Hadamard bound $|w_l|\le3$, then every multiset of absolute values is checked.

## Evidence

- `attacks/round35-repair/W2-A-note.md`, section 7.
- `attacks/round35-repair/referee-R02.md`, S2463.

## History

- 2026-10-30 created in round 35 by agent W2-A, successor of S2463(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N16.md`): Correct. Whole hand enumeration redone: bound $|w_l|\le3$, all multisets, all ranks, all counts. Rank depends only on absolute values. Total $625$ and every $|Q_w|$ confirmed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
