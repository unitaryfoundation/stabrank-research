---
id: S33427
aliases: [S33427]
kind: theorem
title: MW(1) (S33306) and S0338 (c*_2 > 0) together imply S0351 (c*_3 > 0)
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S0309, S33285]
assumes: [S33306, S0338]
concludes: [S0351]
related: [S33426, S33425, S33305, S0353]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md, attacks/round52-first-rungs/25-referee-15.md]
referees: []
superseded_by:
tags: [Dicke, third-layer, product, layer-constant, reduction]
lean:
statement_sha: b3a5a516f87799f5
---

## Statement

If [[S33306]] holds with constant $c$ and $c^*_2>0$ ([[S0338]]), then $\chi(D^n_3)\ge\frac{c\,c^*_2}2\lfloor\frac n2\rfloor\binom{\lceil n/2\rceil}2$ for every $n\ge4$; hence $c^*_3\ge\frac{3}{16}c\,c^*_2>0$ and [[S0351]] holds.

## Description

Reduction card for the second fact stated without a card in the Description of S33306. The split $2\chi(D^n_3)\ge\chi(W_a\otimes D^{n-a}_2)$ ([[S33285]]) at $a=\lfloor\frac n2\rfloor\le b=\lceil\frac n2\rceil$, then MW(1), then $\chi(D^b_2)\ge c^*_2\binom b2$ ([[S0309]]). The right side is $\frac{c\,c^*_2}{32}n^3(1+o(1))$, and $\binom n3\sim\frac{n^3}6$, which gives the constant $\frac3{16}c\,c^*_2$ (the limit defining $c^*_3$ exists, [[S0309]]). With [[S33426]] and [[S0353]]: S0351 holds if and only if both S0338 and MW(1) hold.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.10; checked in `attacks/round52-first-rungs/25-referee-15.md`, Section 1.7.

## History

- 2026-11-21 created in round 52 by referee line 25 (fix card for line 15).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
