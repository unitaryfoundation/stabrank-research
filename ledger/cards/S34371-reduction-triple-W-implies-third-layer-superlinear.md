---
id: S34371
aliases: [S34371]
kind: theorem
title: reduction, chi(W_m^(x)3) >= m^(1+eps) implies chi(D^n_3) >= (n/3 - 1)^(1+eps), hence S33281
status: proved
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S3796, S0314]
assumes: [S34138]
concludes: [S33281]
related: [S34130, S34139, S33284]
proofs: [attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md, attacks/round52-first-rungs/56-referee-47.md]
referees: []
superseded_by:
tags: [Dicke, W-state, reduction, third-layer]
lean:
statement_sha: bd49560a6c8b1167
---

## Statement

If [[S34138]] holds with exponent $\varepsilon>0$, then $\chi(D^n_3)\ge(\frac n3-1)^{1+\varepsilon}$ for all large $n$; in particular [[S33281]] holds (with any exponent smaller than $\varepsilon$).

## Description

Replaces the proposed card S34139 of line 47, which concludes the duplicate question S34136 (same statement as [[S33281]]). With $m=\lfloor n/3\rfloor$, so $m>\frac n3-1$: slice monotonicity [[S0314]] gives $\chi(D^n_3)\ge\chi(D^{3m}_3)$, and the equal-block projection [[S3796]] gives $\chi(D^{3m}_3)\ge\chi(W_m^{\otimes3})\ge m^{1+\varepsilon}$. The general-composition form S34130 is not needed.

## Evidence

`attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md`, section 2; checked in `attacks/round52-first-rungs/56-referee-47.md`, 4.3.

## History

- 2026-11-22 created in round 52 by referee line 56, as the re-pointed form of S34139 (line 47).
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
