---
id: S1125
aliases: [S1125]
kind: conjecture
title: the second Dicke layer has superlinear exact rank - chi(D^n_2) >= n^(1+epsilon) for some epsilon > 0 and all large n
status: stated
priority: normal
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004]
assumes: []
concludes: []
related: [S0338, S0311, S1123, S1124, S0620, S0060, S0346]
proofs: []
referees: [attacks/round29-depth/28-referee-26.md]
superseded_by:
tags: [Dicke, second-layer, lower-bound, open]
lean:
statement_sha: cec1cdd66ae4b008
---

## Statement

There is $\epsilon>0$ such that $\chi(D^n_2)\ge n^{1+\epsilon}$ for all large $n$.

## Description

A strict weakening of [[S0338]] ($\chi(D^n_2)=\Omega(n^2)$, i.e. $c^*_2>0$): S0338 implies this card, not conversely, and no existing card states superlinearity of $\chi(D^n_2)$ (INDEX checked by the round 29 route 28 referee). It is the first open step above the linear bound [[S0311]], the best exact lower bound. Reductions into it: [[S1123]] (from the energy law [[S1124]]), and [[S0634]] at $k=2$ (from $e^{\min}\le Cn^aM^b$ with $a+b<\frac12$). Like S0338 it does not by itself reach the goal.

Known constraints on a counterexample family with $\chi(D^n_2)\le Cn$:
- depth $\le1$ forces $r\ge\rho_2(\delta_{n,2})$ ([[S0346]](1)), and $\rho_2=\Omega((n/\log n)^2)$ ([[S0060]]), so the depth is $\ge2$;
- the depth energy is about $n^2$ ([[S1121]]);
- some piece has depth $\ge3$ for $n\ge466$ when $C\le1$ ([[S1122]]).

## Evidence

`attacks/round29-depth/26-second-layer-exact.md` Hand-back.

## History

- 2026-10-10 created in round 29 by route 26.
- 2026-10-10 checked by round 29 route 28 (`attacks/round29-depth/28-referee-26.md` §5). Not a duplicate: strictly weaker than S0338, and no INDEX card has this statement. Description fixed before first build: coordinator line removed, S0338 relation stated, S0346 cited for the depth-$\ge2$ bullet; `related` += S0346. Status stays stated.
