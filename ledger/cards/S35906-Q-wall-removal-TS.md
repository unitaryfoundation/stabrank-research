---
id: S35906
aliases: [S35906]
kind: question
title: Q - wall removal (TS) - can every decomposition of W_m (x) W_m be traded, at constant cost and constant loss in m, for one in which every term of B-support dimension above m'^(1-kappa) has Schmidt exponent above that level plus log2 B_*(N) + log2(N+1)?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0004, S35900, S35903]
assumes: []
concludes: []
related: [S1125, S0338, S0339, S35907, S35908, S35902, S35905]
proofs: []
referees: []
superseded_by:
tags: [W-state, second-layer, operator-picture, open, round54]
lean:
statement_sha: b790028b6fa34f02
---

## Statement

For a stabilizer decomposition $T$ of $W_{m'}\otimes W_{m'}$ on $A'\cup B'$ and $s\in T$, let $d_s$ be the dimension of the projection of the support of $s$ to the $B'$ coordinates and $r_s$ its Schmidt exponent across $A'|B'$. Call $T$ wall-free at level $D$ if every $s$ with $d_s>D$ has $r_s>D+\log_2\mathcal B_*(|T|)+\log_2(|T|+1)$, with $\mathcal B_*$ as in [[S35900]]. Are there $C\ge1$, $\kappa\in(0,1)$ and $m_0$ such that for every $m\ge m_0$ and every stabilizer decomposition $T$ of $W_m\otimes W_m$ there exist $m'\ge m/C$ and a stabilizer decomposition $T'$ of $W_{m'}\otimes W_{m'}$ with $|T'|\le C|T|$ that is wall-free at level $\lfloor m'^{1-\kappa}\rfloor$?

## Description

The smallest statement found in round 54 line 04 that would let the operator picture finish. [[S35903]] handles wall-free decompositions completely. Every decomposition below $m\lceil m/2\rceil/(D+1)$ terms has a wall term: a term of large support dimension and Schmidt exponent at most $D+\lambda(N)$, such as a product of high-dimensional states. By [[S35902]](c), no stable-rank inequality can ever see such terms. A positive answer gives $\gamma(m,m)\ge m^{1+\kappa}/(4C^{2+\kappa})$ and the milestone [[S1125]] ([[S35907]]). It follows from [[S0338]] ([[S35908]]), using the product decomposition, which has dimension $\le1$. It is not known to follow from superlinearity, and it is not vacuous for decompositions of size between $m^{1+\epsilon}$ and $o(m^2)$, so it is not a restatement of the target. A proof would be a new exchange step: replace a high-dimensional, low-Schmidt-rank term by highly entangled or low-dimensional terms at constant cost.

## Evidence

`attacks/round54-second-layer/04-operator-uncertainty.md`, Section 2.

## History

- 2026-11-22 created in round 54 by line 04.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
