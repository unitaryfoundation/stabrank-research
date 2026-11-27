---
id: S33425
aliases: [S33425]
kind: theorem
title: IIL3 (S33421) and S0338 (c*_2 > 0) together imply S0351, with c*_3 >= eps c*_2
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S0309]
assumes: [S33421, S0338]
concludes: [S0351]
related: [S33296, S33424, S33427, S0353]
proofs: [attacks/round52-first-rungs/25-referee-15.md]
referees: []
superseded_by:
tags: [Dicke, layer-constant, growth-law, reduction]
lean:
statement_sha: 7ad87d478081303a
---

## Statement

If [[S33421]] holds with constants $\epsilon,C$ and $c^*_2>0$ ([[S0338]]), then $c^*_3\ge\epsilon c^*_2$; in particular [[S0351]] holds.

## Description

Reduction card; the integrated replacement of [[S33296]]. By [[S0309]], $\chi(D^m_2)\ge c^*_2\binom m2$ for every $m\ge2$, so $\chi(D^n_3)\ge\epsilon c^*_2\sum_{m=2}^{n-1}\binom m2-C=\epsilon c^*_2\binom n3-C$. Divide by $\binom n3$ and use that the limit defining $c^*_3$ exists ([[S0309]]). With [[S33424]] and [[S0353]]: S0351 holds if and only if both S0338 and IIL3 hold.

## Evidence

`attacks/round52-first-rungs/25-referee-15.md`, Section 1.8.

## History

- 2026-11-21 created in round 52 by referee line 25 (fix card for line 15).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
