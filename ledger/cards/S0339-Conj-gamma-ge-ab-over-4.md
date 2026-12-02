---
id: S0339
aliases: [S0339]
kind: conjecture
title: gamma(a,b) >= ab/4 for all a, b >= 1 (verified for ab <= 20)
status: stated
priority: parked
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301]
related: [S0338, S0336]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, lower-bound]
statement_sha: 23e9b77a87238a21
---

## Statement

$\gamma(a,b)=\chi(W_a\otimes W_b)\ge ab/4$ for all $a,b\ge1$.

## Description

Note 6b, Problem 9. Holds at every cell with $\min(a,b)\le2$ and at $(3,3)$, $(3,4)$, $(3,5)$, $(3,6)$, $(4,4)$, $(4,5)$ ([[S0321]] to [[S0324]], [[S0350]]); the smallest open cells are $(3,7)$, $(3,8)$, $(4,6)$. Would be sharp along the powers of three up to an additive $3/4$ ([[S0319]]). Implies [[S0338]] with $c^{**}=1/4$.

## Evidence

`writeup/series/06b_two_w_states.tex` (Problem 9), `writeup/series/06g_layer_constants_more.tex` (Theorem 4).

## History

- 2026-10-02 card created from Note 6b of the Dicke series.
- 2026-10-03 the implication to [[S0338]] is carded as [[S0356]].
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
- 2026-12-02 consistent and strict at $(4,5)$: $\gamma(4,5)=6>5=ab/4$ ([[S43980]]).
