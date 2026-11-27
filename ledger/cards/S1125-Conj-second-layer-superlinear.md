---
id: S1125
aliases: [S1125]
kind: theorem
title: the second Dicke layer has superlinear exact rank - chi(D^n_2) >= n^(1+epsilon) for some epsilon > 0 and all large n
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0004, S37385]
assumes: []
concludes: []
related: [S0338, S0311, S1123, S1124, S0620, S0060, S0346, S37263, S37303, S37421]
proofs: [attacks/round56-milestone/04-many-centres.md, attacks/round56-milestone/01-ull-window.md, attacks/round56-milestone/02-ull-adversary.md]
referees: [attacks/round56-milestone/11-referee-04a.md, attacks/round56-milestone/12-referee-04b.md, attacks/round56-milestone/08-referee-01a.md, attacks/round56-milestone/09-referee-01b.md, attacks/round56-milestone/05-referee-02a.md, attacks/round56-milestone/06-referee-02b.md]
superseded_by:
tags: [Dicke, second-layer, lower-bound, NORM-BASED]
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
- 2026-11-21 priority set to milestone (new priority, user request): the first open step above the linear bound, worth proving in its own right. The implication from [[S0338]] stated in the Description has no reduction card yet.
- 2026-11-23 rounds 53-56 adoption: proved in round 56: S37385 gives chi(D^n_2) >= n^{6/5-o(1)} (referees 11, 12); independent proofs S37263 (n^{8/7-o(1)}, referees 08, 09) and S37303 (every eps < 0.0718, referees 05, 06); NORM-BASED via S2303(2); kind changed from conjecture to theorem; the earlier referees entry (a statement check) is in History.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was milestone.
