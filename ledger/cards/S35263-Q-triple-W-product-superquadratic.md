---
id: S35263
aliases: [S35263]
kind: question
title: Q3W_2 - is chi(W_m (x) W_m (x) W_m) >= m^(2+eps) for some eps > 0? (implied by S35211, implies the goal)
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S34138, S35211, S34130, S0622, S0023, S0339, S33120, S35264, S35265]
proofs: []
referees: []
superseded_by:
tags: [W-state, Dicke, third-layer, open, lower-bound, goal-chain, support-rank]
lean:
statement_sha: 7acb4e1b78b8b213
---

## Statement

Do there exist $c,\varepsilon>0$ with $\chi(W_m\otimes W_m\otimes W_m)\ge c\,m^{2+\varepsilon}$ for all $m\ge1$?

## Description

The superquadratic form of [[S34138]] (which asks for $m^{1+\varepsilon}$). It sits in the goal chain between [[S35211]] and the goal: S35211 implies it ([[S35264]]: $W_m^{\otimes3}$ is a weight-3 vector of support $m^3$), and it implies $\chi(D^n_3)\ge c'n^{2+\varepsilon}$, hence [[S0622]] at $k=3$ and [[S0023]] ([[S35265]]). No converse to S35211 is known, so it is a sufficient target at most as hard as S35211.

Known: $\gamma(m,m)\le\chi(W_m^{\otimes3})\le\lceil m/2\rceil\gamma(m,m)\le\frac{m^3}8+O(m^2)$, with $\gamma(m,m)=\chi(W_m\otimes W_m)\ge\lceil m/2\rceil$ and conjecturally $\ge m^2/4$ ([[S0339]]). Under S0339 the question says that one more $W_m$ factor multiplies the rank of $\psi=W_m\otimes W_m$ by $m^\varepsilon$, a multiplicative form of $W$-stability; the known forms are additive ($\chi(\phi\otimes W_b)\ge\lceil b/2\rceil+1$, [[S33120]]). A negative answer, $\chi(W_m^{\otimes3})=O(m^2)$, refutes S35211.

## Evidence

`attacks/round53-pg/02-support-rank-adversary.md`, Proposition 1.10 and Section 2.

## History

- 2026-11-22 created in round 53 by line 02.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
