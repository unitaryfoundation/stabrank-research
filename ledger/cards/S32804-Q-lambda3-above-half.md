---
id: S32804
aliases: [S32804]
kind: question
title: is lambda(3) > 1/2, i.e. gamma(3,b) >= (1/2 + eps) b - C? (R1 of round 52)
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0301, S0350]
related: [S0366, S0368, S0320, S32800, S32802, S32805, S32806]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, lower-bound, layer-constant]
lean:
statement_sha: 8c5fcefbbc8d6c04
---

## Statement

Is $\lambda(3)=\lim_b\gamma(3,b)/b>\frac12$, where $\gamma(3,b)=\chi(W_3\otimes W_b)$ ([[S0350]])?

## Description

R1 of the round-52 brief. Equivalent ([[S0366]]): $\gamma(3,2k)-\gamma(3,2k-2)=2$ for a positive density of $k$. Known $\frac12\le\lambda(3)\le\frac56$ ([[S0350]]). A positive answer gives $\liminf_n\chi(D^n_2)/n>\frac12$ through [[S0320]]. Reductions to it: [[S0368]] (entangled terms), [[S32806]] (Schmidt-rank-4 terms of large $R$-dimension). If the coordinator already holds a card for R1, merge this one into it.

## Evidence

`attacks/round52-first-rungs/00-brief.md`; `attacks/round52-first-rungs/01-lambda3-entangled.md`.

## History

- 2026-11-21 created in round 52 by line 01.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
