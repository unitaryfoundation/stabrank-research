---
id: S0353
aliases: [S0353]
kind: theorem
title: c*_k > 0 for some k >= 2 gives c*_j > 0 for all j <= k; c*_3 > 0 implies c*_2 > 0
status: refereed
priority: archived
date: 2026-10-03
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0313]
assumes: [S0351]
concludes: [S0338]
related: [S0310]
proofs: [writeup/series/06g_layer_constants_more.tex]
referees: [attacks/round37-referee/referee-R24.md]
superseded_by:
tags: [Dicke, layer-constant, reduction]
statement_sha: c098f5aa21e0f49b
---

## Statement

If $c^*_k>0$ for some $k\ge2$, then $c^*_j>0$ for every $1\le j\le k$. In particular $c^*_3>0$ ([[S0351]]) implies $c^*_2>0$ ([[S0338]]).

## Description

Reduction card. Contrapositive of part (1) of [[S0313]]: if $c^*_j=0$ then $c^*_k=0$ for every $k\ge j$. So [[S0338]] is necessary for the layer-constant route to the goal at every $k\ge2$: a proof of $c^*_k>0$ at any layer proves it, and a refutation of it gives $c^*_k=0$ for all $k\ge2$ and closes the route. Positivity is not known to propagate upward.

## Evidence

`writeup/series/06g_layer_constants_more.tex` (Theorem 1, part 1); `writeup/series/06d_layer_constants.tex` (Problem 4: positivity propagates downward in $k$).

## History

- 2026-10-03 card created; contrapositive of S0313.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R24.md`): Correct. Contrapositive of S0313(1): $c^*_k\le c^*_jc^*_{k-j}$, re-derived from the tensor identity for hypergraph products, forces $c^*_j>0$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
