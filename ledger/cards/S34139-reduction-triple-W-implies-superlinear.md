---
id: S34139
aliases: [S34139]
kind: theorem
title: reduction, chi(W_m^(x)3) >= m^(1+eps) implies chi(D^n_3) >= (n/3 - 1)^(1+eps)
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S34130, S0314]
assumes: [S34138]
concludes: [S33281]
related: []
proofs: [attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md]
referees: []
superseded_by: S34371
tags: [Dicke, W-state, reduction]
lean:
statement_sha: 6b1be43d7b625a8c
---

## Statement

If [[S34138]] holds with exponent $\varepsilon$, then $\chi(D^n_3)\ge(n/3-1)^{1+\varepsilon}$ for all large $n$; in particular [[S34136]] holds, with any smaller exponent.

## Description

With $m=\lfloor n/3\rfloor$: $\chi(D^n_3)\ge\chi(D^{3m}_3)$ by slice monotonicity [[S0314]], and $\chi(D^{3m}_3)\ge\chi(W_m^{\otimes3})$ by the block-parity projection [[S34130]].

## Evidence

`attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md`, section 2.

## History

- 2026-11-22 created in round 52 by line 47.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S34371 (referee).
