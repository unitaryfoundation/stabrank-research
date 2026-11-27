---
id: S0126
aliases: [S0126]
kind: theorem
title: separation lemma: a piece that alone separates two points has valuation >= e-2 in any depth-e relation
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100]
related: [S0107, S0057, S0127]
proofs: [attacks/round25-exchange/02-rigid-spans.md]
referees: [attacks/round28-amax/04-referee-r25-02.md, attacks/round36-referee/referee-N75.md]
superseded_by:
tags: [exact, 2-adic, depth, pointwise, exchange]
statement_sha: 735189b13a77d802
---

## Statement

Let $\varpi^et=\sum_{l}g_ls_l$ with $t\in R^{2^n}$, $g_l\in R$, and unnormalised Clifford pieces $s_l=\tau_l\mathbf 1_{A_l}$ (values in $\mu_4\cup\{0\}$). If $s_j$ *exclusively separates* two points $x,x'$ (i.e. $s_j(x)\ne s_j(x')$ and $s_l(x)=s_l(x')$ for all $l\ne j$), then $v(g_j)\ge e-v(s_j(x)-s_j(x'))$: $v(g_j)\ge e-2$ if the two values have ratio $-1$, $\ge e-1$ if the ratio is $\pm i$, and $\ge e$ if exactly one value is $0$. In particular, in a deep web of depth $e\ge3$ no unit-coefficient piece exclusively separates any pair of points: the level sets of the other pieces refine its own.

## Description

A pointwise, basis-free necessary condition for depth, generalising "no private points" ([[S0107]](2)): subtract the relation at $x$ and $x'$. It says depth needs phase coincidences: a piece whose values are generic relative to the others is shallow relative to the web. Consequences: single-flat families with no functional dependence among the phases are shallow ([[S0127]]); for rank-attaining decompositions of $\mathbf 1_{\Lambda_5}$ ([[S0057]]) the deepest pieces are pointwise determined by the others, a constraint usable without any Pauli invariance.

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Thm 4.1.

## History

- 2026-10-02 created and proved in round 25 by agent 02.
- 2026-10-07 refereed Correct, round 28 route 04 (`attacks/round28-amax/04-referee-r25-02.md`).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N75.md`): Correct. Subtracting at $x,x'$ gives $\varpi^e(t(x)-t(x'))=g_j(s_j(x)-s_j(x'))$, with differences of valuation $2,1,0$. A unit $g_j$ with $e\ge3$ is impossible, which is the refinement clause. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
