---
id: S0338
aliases: [S0338]
kind: conjecture
title: c*_2 > 0: the second Dicke layer has quadratic rank (equivalently c** > 0, gamma(m,m) = Omega(m^2))
status: stated
priority: parked
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0309, S0320]
related: [S0336, S0339, S0045, S0023]
proofs: []
referees: []
superseded_by:
tags: [Dicke, W-state, open, lower-bound]
statement_sha: 9cb649a0a2f6e1b4
---

## Statement

$c^*_2>0$, that is, $\chi(D^n_2)=\Omega(n^2)$. Equivalently ([[S0320]]) $c^{**}>0$, that is, $\gamma(m,m)=\chi(W_m\otimes W_m)=\Omega(m^2)$.

## Description

Note 6, Problem 6, and Note 6d, Problem 4 ($c^*_k>0$ for every $k\ge2$; by [[S0313]] positivity fails from some threshold on if it fails at all, so $k=2$ is the first case). Known: $3/16\ge c^*_2\ge0$, the lower bound only linear ([[S0311]]), $\gamma(a,b)\ge ab/4$ at every cell with $ab\le20$ ([[S0350]]). The one concrete route is [[S0336]]. Not the project goal (that is superquadratic at $k=5$, [[S0045]]), but the obstruction notes [[S0340]], [[S0341]], [[S0343]], and [[S0346]] record which routes cap below quadratic already here.

Necessary for the layer-constant route at every layer (added 2026-10-03): by the contrapositive of [[S0313]], recorded as [[S0353]], $c^*_k>0$ for any $k\ge2$ implies $c^*_2>0$. So every proof of the goal [[S0023]] through a positive layer constant ([[S0351]] with [[S0352]], or any higher layer) proves this conjecture first, and a refutation gives $c^*_k=0$ for all $k\ge2$. This conjecture alone gives only $\chi(T^{\otimes m})=\Omega(m^2)$ and does not reach the goal. Reductions into it: [[S0355]] (from [[S0336]]), [[S0356]] (from [[S0339]]), [[S0353]] (from [[S0351]]).

## Evidence

`writeup/series/06_second_layer.tex` (Problem 6), `writeup/series/06d_layer_constants.tex` (Problem 4).

## Attempts

- 2026-11-25 `attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md` **partial**: proves the full weight-2 support law S_2(K) <= K^(5/3+o(1)) ([[S40442]]) and cross-block R5 move ([[S40448]]), but direct D^n_2 / two-block W_m x W_m closure remains stalled at n^(6/5) (d_u = Theta(n^(4/5))) and globally capped at n^(4/3) by [[S40524]].
- 2026-11-25 `attacks/round62-dicke-beyond-32-25/08-attacking-BJ-and-layer2-3-exponents.md` **partial**: coordinate-support local closure ([[S40800]]) pins any m^(6/5+eps) (resp. m^(32/25+eps)) decomposition to average block-A coordinate support >= m^(1-5eps-o(1)) and reduces beating 6/5 and 32/25 to SC(eta) ([[S40803]], [[S40804]], fixing [[S40410]]'s S0319 calibration conflict [[S40802]](b)); random restriction ([[S40686]]) forces unconditional m^(4/15-o(1)) single-halving drops ([[S40801]](a)), while multi-move epochs hit the exact m^(6/5) rate and slice closure hits the Z_S primal-dual barrier ([[S40801]](b)).

## History

- 2026-10-02 card created from Notes 6 and 6d of the Dicke series.
- 2026-10-03 priority set to high: necessary for the layer-constant route at every k >= 2 ([[S0353]], contrapositive of [[S0313]]); reduction cards [[S0353]], [[S0355]], [[S0356]] conclude this card.
- 2026-11-21 priority set to milestone (new priority, user request): worth proving in its own right although no chain reaches the goal from it; Weights now lists the chains into it ([[S0336]], [[S0339]], [[S0351]]).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was milestone.
