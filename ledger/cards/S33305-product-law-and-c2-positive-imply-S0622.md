---
id: S33305
aliases: [S33305]
kind: theorem
title: the product law MW(theta) (S33303) and S0338 together imply S0622 at k = 3
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S0309, S33285]
assumes: [S33303, S0338]
concludes: [S0622]
related: [S0623, S33304, S33307]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, third-layer, product, reduction, super-quadratic]
lean:
statement_sha: 4e915f4658db9fbe
---

## Statement

If [[S33303]] holds with constants $\theta,c$ and $c^*_2>0$ ([[S0338]]), then $\chi(D^n_3)\ge\frac{c\,c^*_2}2\lfloor\frac n2\rfloor^\theta\binom{\lceil n/2\rceil}2$ for $n\ge4$. So [[S0622]] holds with $k=3$ and every exponent $2+\epsilon$, $\epsilon<\theta$.

## Description

Reduction card. As in [[S33304]], using $\chi(D^b_2)\ge c^*_2\binom b2$ ([[S0309]]). The right side has order $n^{2+\theta}$.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.10.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
