---
id: S33422
aliases: [S33422]
kind: theorem
title: IIL3 (S33421) and S1125 together imply S0622 at k = 3
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S1125]
assumes: [S33421]
concludes: [S0622]
related: [S33295, S33292, S0623, S33307, S33309]
proofs: [attacks/round52-first-rungs/25-referee-15.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, growth-law, reduction, super-quadratic]
lean:
statement_sha: 74e40bad6b66cbb7
---

## Statement

If [[S33421]] holds with constants $\epsilon,C$ and [[S1125]] holds with exponent $\epsilon'$, then $\chi(D^n_3)\ge n^{2+\epsilon'/2}$ for all large $n$. So [[S0622]] holds with $k=3$.

## Description

Reduction card; the integrated replacement of [[S33295]], with the weaker hypothesis [[S33421]] in place of IL3 ([[S33292]]). If S1125 holds for $m\ge m_0$, then $\chi(D^n_3)\ge\epsilon\sum_{m=m_0}^{n-1}m^{1+\epsilon'}-C\ge\epsilon\frac{(n-1)^{2+\epsilon'}-m_0^{2+\epsilon'}}{2+\epsilon'}-C$, by comparison with $\int_{m_0-1}^{n-1}x^{1+\epsilon'}dx$, and this exceeds $n^{2+\epsilon'/2}$ for large $n$. With [[S0623]] it reaches the goal [[S0023]].

Since IIL3 is implied both by IL3 ([[S33423]]) and by [[S0351]] ([[S33424]]), this card subsumes S33295 and isolates the cross-layer input that the layer-constant route needs anyway.

## Evidence

`attacks/round52-first-rungs/25-referee-15.md`, Section 1.8.

## History

- 2026-11-21 created in round 52 by referee line 25 (fix card for line 15).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-23 rounds 53-56 adoption: hypothesis now a theorem, moved to uses: S1125.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
