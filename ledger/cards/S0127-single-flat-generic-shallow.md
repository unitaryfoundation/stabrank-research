---
id: S0127
aliases: [S0127]
kind: proposition
title: single-flat families whose phases are not functions of each other have depth <= 2 (Kerdock clusters shallow)
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0100, S0101, S0126, S0120]
related: [S0107, S0120, S0131]
proofs: [attacks/round25-exchange/02-rigid-spans.md]
referees: [attacks/round28-amax/04-referee-r25-02.md, attacks/round36-referee/referee-N70.md]
superseded_by:
tags: [exact, 2-adic, depth, single-flat, kerdock]
statement_sha: e782c557a293fb29
---

## Statement

Let $s_l=i^{Q_l}\mathbf 1_A$ ($l\le M$) be independent Clifford phases on one flat $A$, $Q_l$ $\mathbb Z_4$-valued. If $Q_j$ is not constant on the fibres of $x\mapsto(Q_l(x))_{l\ne j}$ (i.e. $Q_j$ is not a function of the other phases on $A$), then $v(g_j)\ge e-2$ in every relation $\varpi^et=\sum_lg_ls_l$ with $t$ integral. If this holds for every $j$, every integral $t$ in the span has depth $\le2$ in the given basis, and $a_{\max}(V)\le2$ whenever the basis is lattice-rigid ([[S0101]]), in particular whenever $V$ is rigid.

## Description

Direct consequence of the separation lemma [[S0126]]: a point pair in a common fibre of the other phases is exclusively separated by $s_j$. Applies to Kerdock / MUB-type clusters on one flat with pairwise bent differences as soon as no form is a (nonlinear) function of the others, answering round 25 route 01 Question 4.7 for such clusters: they are pairwise rigid but shallow. Large single-flat depth needs thin phase patterns (phases functionally dependent on each other), which is where extra rays appear.

## Evidence

`attacks/round25-exchange/02-rigid-spans.md` Cor 4.2.

## History

- 2026-10-02 created and proved in round 25 by agent 02.
- 2026-10-07 refereed Correct, round 28 route 04 (`attacks/round28-amax/04-referee-r25-02.md`).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N70.md`): Correct. Subtract the relation at two points of a fibre of the other phases: $v(g_j)\ge e-2$. Depth, $a_{\max}$ and the rigid case follow by S0101. |
- 2026-10-31 Per attacks/round36-referee/referee-N70.md, rigid, lattice-rigid and the implication between them are read off S0120.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
