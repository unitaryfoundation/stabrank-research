---
id: S34764
aliases: [S34764]
kind: question
title: junk rank of 7-set packings - is inf chi(sum over B of |1_B>)/|B-family| = 0 over families of 7-sets with pairwise intersections <= 2? (proved - c*_3 <= (2 + rho*)/35, rho* <= 1/3)
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0309, S34132]
assumes: []
concludes: []
related: [S34760, S34761, S34762, S34763, S0312, S0064, S0030]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, layer-constant, upper-bound, open, junk]
lean:
statement_sha: 0dab962ec372e4d4
---

## Statement

For a finite family $\mathcal B$ of 7-subsets of some finite set with pairwise intersections of size $\le2$, let $\rho(\mathcal B)=\chi\big(\sum_{B\in\mathcal B}|\mathbf 1_B\rangle\big)/|\mathcal B|$, and let $\rho^*=\inf_{\mathcal B}\rho(\mathcal B)$. Is $\rho^*=0$?

## Description

Proved around it (`attacks/round52-first-rungs/69-subcubic-third-layer.md`):
- $c^*_3\le\frac{2+\rho(\mathcal B)}{35}$ for every such family. One sieve pair per block (two terms, $\mathbf 1_{\binom B3}+|\mathbf 1_B\rangle$, [[S34132]]) plus a decomposition of minus the junk $\sum_B|\mathbf 1_B\rangle$ decompose the 3-graph $\bigcup_B\binom B3$ with $35|\mathcal B|$ edges; then [[S0309]].
- $\rho^*\le\frac13$: hexads, [[S34760]], [[S34761]]. The 2-point pairing gives $\frac12$ ([[S0064]]).
- The junk set $J=\{\mathbf 1_B\}$ is a Sidon set: no zero 4-sums ([[S34762]](a)). So flats inside $J$ have at most 2 points, and any decomposition with $\rho<\frac12$ must use points outside $J$ that cancel (links). A decomposition of $\mathbf 1_J$ by terms whose supports have dimension $\le2$ (resp. $\le3$) has $\ge|J|/3$ (resp. $|J|/4$) terms, since every point of $J$ lies in some support and such a flat holds $\le3$ (resp. $\le4$) points of $J$ (as in [[S34762]]).

A yes gives $c^*_3\le\frac2{35}$, the ceiling of all 7-block sieve schemes. It is a constant question and does not bear on [[S0351]]. A natural sub-question: is $\chi(\mathbf 1_J)\ge c|J|$ for every Sidon set $J\subseteq\mathbb F_2^n$? It holds for $J=\{e_1,\dots,e_n\}$ ($\chi(W_n)=\lceil n/2\rceil$, [[S0030]]); I know no lower bound beyond $2$ in general. The dimension-3 cleaner design of the route file (Section 1.5, item 4) would give $\rho\le\frac14$.

## Evidence

`attacks/round52-first-rungs/69-subcubic-third-layer.md`, Sections 1.3, 1.5, 2.

## History

- 2026-11-22 created in round 52 by line 69.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
