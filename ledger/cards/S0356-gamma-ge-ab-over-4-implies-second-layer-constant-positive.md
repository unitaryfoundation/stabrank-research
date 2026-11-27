---
id: S0356
aliases: [S0356]
kind: theorem
title: gamma(a,b) >= ab/4 for all a, b gives c** >= 1/4 and c*_2 >= 1/8 > 0
status: refereed
priority: archived
date: 2026-10-03
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0320]
assumes: [S0339]
concludes: [S0338]
related: [S0355]
proofs: [writeup/series/06_second_layer.tex]
referees: [attacks/round37-referee/referee-R24.md]
superseded_by:
tags: [W-state, Dicke, layer-constant, reduction]
statement_sha: aa45a28d21c135e8
---

## Statement

If $\gamma(a,b)\ge ab/4$ for all $a,b\ge1$ ([[S0339]]), then $c^{**}\ge1/4$, $c^*\ge1/16$, and $c^*_2\ge1/8>0$ ([[S0338]]).

## Description

Reduction card. Proof: $c^{**}=\inf_{a,b}\gamma(a,b)/(ab)\ge1/4$ by definition ([[S0301]]), $c^*\ge c^{**}/4$ by [[S0320]], and $c^*_2=2c^*$. Recorded as prose in [[S0339]] before this card.

## Evidence

`writeup/series/06_second_layer.tex` (Theorem 4).

## History

- 2026-10-03 card created; one line from S0320.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R24.md`): Correct. $c^{**}\ge1/4$ by definition, $c^*\ge c^{**}/4$ by Note 6 Thm 4, $c^*_2=2c^*$ by S0301. Direct check along $n=2m$ gives $1/8$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
