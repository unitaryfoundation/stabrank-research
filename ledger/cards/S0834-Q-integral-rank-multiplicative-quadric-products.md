---
id: S0834
aliases: [S0834]
kind: question
title: Q - is integral rank multiplicative on tensor products of quadric level sets (sieve-tower vectors)?
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0820, S0822]
related: [S0832, S0125, S0588, S0828, S0821, S0134]
proofs: []
referees: [attacks/round29-depth/18-referee-11.md]
superseded_by:
tags: [question, integral-rank, tower, round29]
statement_sha: b0aaf2a80ad7116e
---

## Statement

Is there $c>0$ such that for quadric level sets $Q_1,\dots,Q_m$ (on disjoint blocks of qubits) of half-rank $r$ each, $\chi_R(\mathbf 1_{Q_1}\otimes\cdots\otimes\mathbf 1_{Q_m})\ge(cr)^m$? A sufficient condition: $\rho_2(g_1\otimes\cdots\otimes g_m)\ge(cr)^m$, where $g_j=\mathbf 1_{Q_j}\bmod\varpi$ and $\otimes$ is the product of functions on disjoint blocks.

## Description

Upper bound $(r+1)^m$ by tensoring ladders ([[S0822]]); lower bound $r$ only, rigorously by restriction to a point of $Q_2\times\cdots\times Q_m$ in the other blocks (coordinate restrictions of stabilizer states are stabilizer states or $0$). The shadow form is sufficient, not equivalent, since $\chi_R\ge\rho_2$ ([[S0821]](ii)). A yes refutes [[S0832]] for every $C$: with $m=\sqrt n$ blocks of half-rank about $\sqrt n/2$, $\chi\le2^{\sqrt n}$ while $\chi_R\ge(c\sqrt n/2)^{\sqrt n}$. It is consistent with [[S0828]] on the tower spans $V_2^{\otimes m}$ themselves ($a_{\max}=2\log_2M$); on rank-attaining spans of the product vector this would need $\chi=2^m$, open ([[S0134]]).

## Evidence

`attacks/round29-depth/11-enlargement.md` Corollary B5.5, Question B5.6.

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 checked by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 9). Statement corrected before first build: old "Equivalently at the shadow level, is $\rho_2(q_1\otimes\cdots\otimes q_m)\ge(cr)^m$?" (wrong: the shadow bound only implies the $\chi_R$ bound, and the shadow of the product is $\prod g_j$, not $\otimes q_j$); new "A sufficient condition: $\rho_2(g_1\otimes\cdots\otimes g_m)\ge(cr)^m$, ...". Description: lower bound $r$ made rigorous; S0828 remark softened.
- 2026-10-10 round 29 route 19 (referee route 32): answered positively at $m=2$ for all computed sizes ($n\le8$): $\rho_2$, hence $\chi_R$, equals the product in five exact cases, and `4:0 x 4:0` has $\rho_2\ge6$ against the additive value $5$ ([[S0990]]). Exact multiplicativity conjectured in [[S0991]].
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
