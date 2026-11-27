---
id: S33424
aliases: [S33424]
kind: theorem
title: S0351 (c*_3 > 0) implies IIL3 (S33421) with eps = c*_3 and C = 0
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S0309]
assumes: [S0351]
concludes: [S33421]
related: [S33422, S33423, S33425, S33426]
proofs: [attacks/round52-first-rungs/25-referee-15.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, layer-constant, growth-law, reduction]
lean:
statement_sha: 785246f04171beec
---

## Statement

If $c^*_3>0$ ([[S0351]]), then $\chi(D^n_3)\ge c^*_3\sum_{m=2}^{n-1}\chi(D^m_2)$ for every $n\ge3$; in particular [[S33421]] holds.

## Description

Reduction card. By [[S0309]], $\chi(D^n_3)\ge c^*_3\binom n3$ for every $n\ge3$. The hockey-stick identity gives $\binom n3=\sum_{m=2}^{n-1}\binom m2$, and $\chi(D^m_2)\le\binom m2$ (one basis state per edge). So the integrated increment law is necessary for the layer-constant route at $k=3$: every proof of S0351 proves it. The pointwise law IL3 ([[S33292]]) is not known to follow from S0351. Together with [[S33425]]: given [[S0338]], IIL3 is equivalent to S0351.

## Evidence

`attacks/round52-first-rungs/25-referee-15.md`, Section 1.8.

## History

- 2026-11-21 created in round 52 by referee line 25 (fix card for line 15).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
