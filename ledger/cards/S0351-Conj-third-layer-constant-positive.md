---
id: S0351
aliases: [S0351]
kind: conjecture
title: c*_3 > 0: the third Dicke layer has cubic rank, chi(D^n_3) = Omega(n^3)
status: stated
priority: high
date: 2026-10-03
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0309]
related: [S0338, S0312, S0313, S0023, S0045]
proofs: []
referees: []
superseded_by:
tags: [Dicke, layer-constant, open, lower-bound]
statement_sha: 140e4dc28372e70b
---

## Statement

$c^*_3>0$, that is, $\chi(D^n_3)=\Omega(n^3)$.

## Description

The case $k=3$ of Note 6d, Problem 4 ($c^*_k>0$ for $k\ge2$); the two forms are equivalent by [[S0309]]. It is the lowest layer at which positivity of the layer constant is superquadratic: it gives the goal [[S0023]] in one step ([[S0352]]), with exponent $3$. It implies $c^*_2>0$ ([[S0338]]) by [[S0353]], so the second layer is a necessary first case. Known: $0\le c^*_3\le1/12$ ([[S0312]]), the lower bound for $\chi(D^n_3)$ only linear ([[S0311]]). No route specific to $k=3$ is recorded; the obstruction notes [[S0340]], [[S0341]], [[S0343]], [[S0346]] apply already at $k=2$. It also gives Farrokh's working goal [[S0045]] with exponent $3$, since $\chi(D^n_5)\ge\chi(D^{n-2}_3)$ by slice monotonicity ([[S0314]]); that implication has no reduction card.

## Evidence

`writeup/series/06d_layer_constants.tex` (Problem 4).

## History

- 2026-10-03 card created so that the layer-constant route to the goal is in the ledger.
