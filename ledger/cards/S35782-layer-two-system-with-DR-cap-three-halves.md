---
id: S35782
aliases: [S35782]
kind: proposition
title: with the dichotomy-restriction inequality the layer-2 system is still capped at 3n/2 + O(log n) - add the n halves to the separating-flat cap
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S35780, S35781]
assumes: []
concludes: []
related: [S35662, S35783, S1125, S32867]
proofs: [attacks/round54-second-layer/01-inequality-system.md]
referees: [attacks/round54-second-layer/08-referee-01.md]
superseded_by:
tags: [Dicke, second-layer, barrier, cap]
lean:
statement_sha: 437e7890abe62a78
---

## Statement

For large $n$, the configuration $\Sigma^\sharp=\Sigma^\flat\cup\{\mathbf 1_{H_i}:2\le i\le n\}$, where $\Sigma^\flat$ is the configuration of [[S35780]] and $H_i=\{x:|x|\text{ even},\ x_i=1\}$, satisfies every inequality listed in [[S35780]] and the inequality of [[S35781]] for $g=\delta_{n,2}$ at every flat $W$ (with restriction values $\le\lfloor n/2\rfloor+1$); it has $K_0+n+\lceil192\ln n\rceil$ members.

## Description

On a flat $W\subseteq\mathrm{Even}$ of dimension $\ge1$ the halves $H_i$ with $x_i$ non-constant on $W$ are partial and miss at most one point of $W$, so the dense-cover alternative of [[S35781]] always holds (the argument of [[S35662]]); the halves through a pair contain its whole face, and those not through it only weaken the face inequalities. So the inequality system of line 01 round 54, with exact vanishing used once through [[S35781]], proves no superlinear bound for $\chi(D^n_2)$; whether it proves R2 is the open question [[S35783]].

## Evidence

`attacks/round54-second-layer/01-inequality-system.md`, Section 1.4 (Proposition 1.6(b)).

## History

- 2026-11-22 created in round 54 by line 01.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/08-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
