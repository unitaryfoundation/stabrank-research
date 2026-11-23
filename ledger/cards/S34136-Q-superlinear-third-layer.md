---
id: S34136
aliases: [S34136]
kind: question
title: Q - is chi(D^n_3) >= n^(1+eps) for some eps > 0 and all large n?
status: deprecated
priority: high
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S0351, S0311, S0302, S34137, S34139]
proofs: []
referees: []
superseded_by: S33281
tags: [Dicke, third-layer, open, lower-bound]
lean:
statement_sha: 49c46240ff1b59ff
---

## Statement

Does there exist $\varepsilon>0$ with $\chi(D^n_3)\ge n^{1+\varepsilon}$ for all sufficiently large $n$?

## Description

This is the first superlinear rung below the cubic conjecture [[S0351]]; the known lower bound is linear ([[S0311]]). Through [[S0302]] it gives $\chi(T^{\otimes m})=\Omega(m^{1+\varepsilon})$, which beats the published $\Omega(m^2/\log m)$ only at $\varepsilon=1$. Reductions to it: [[S34137]] (from SC, [[S34135]]) and [[S34139]] (from the triple $W$-product question [[S34138]]).

## Evidence

`attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md`.

## History

- 2026-11-22 created in round 52 by line 47.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S33281 (referee).
