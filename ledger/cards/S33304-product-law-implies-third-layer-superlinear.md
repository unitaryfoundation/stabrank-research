---
id: S33304
aliases: [S33304]
kind: theorem
title: the product law MW(theta) (S33303) implies chi(D^n_3) >= (c/2) floor(n/2)^theta chi(D^ceil(n/2)_2), hence S33281
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0311, S33285]
assumes: [S33303]
concludes: [S33281]
related: [S33305, S33307]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, third-layer, product, reduction]
lean:
statement_sha: ba56142b04ce1765
---

## Statement

If [[S33303]] holds with constants $\theta,c$, then $\chi(D^n_3)\ge\frac c2\lfloor\frac n2\rfloor^\theta\chi(D^{\lceil n/2\rceil}_2)$ for every $n\ge4$. In particular $\chi(D^n_3)\ge\frac c4\lfloor\frac n2\rfloor^\theta(\lceil\frac n2\rceil-1)$, and [[S33281]] holds.

## Description

Reduction card. Apply the split $2\chi(D^n_3)\ge\chi(W_a\otimes D^{n-a}_2)$ of [[S33285]] with $a=\lfloor n/2\rfloor\le b=\lceil n/2\rceil$. Then use MW($\theta$) and $\chi(D^b_2)\ge\frac{b-1}2$ ([[S0311]]).

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.10.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
