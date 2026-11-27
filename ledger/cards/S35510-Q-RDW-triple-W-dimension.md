---
id: S35510
aliases: [S35510]
kind: question
title: Q - does some near-optimal decomposition of W_m (x) W_m (x) W_m have root-mean-square two-block projected dimension at most m^(1-theta)?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S34138, S35504, S35512, S35506]
proofs: []
referees: []
superseded_by:
tags: [W-state, third-layer, dimension, open]
lean:
statement_sha: 5cd29f6da7d2e285
---

## Statement

Are there $\theta>0$, $C\ge1$ and $m_0$ such that for every $m\ge m_0$ some finite set $T$ of stabilizer states with $W_m\otimes W_m\otimes W_m\in\operatorname{span}T$ (blocks $B_1,B_2,B_3$) has $|T|\le C\chi(W_m^{\otimes3})$ and $\sum_{s\in T}(d_{12}(s)+2)^2\le C|T|m^{2-2\theta}$, where $d_{12}(s)$ is the dimension of the coordinate projection of $\mathrm{supp}\,s$ to $B_1\cup B_2$?

## Description

The $W$-product form of [[S35506]]. A yes gives $\chi(W_m^{\otimes3})\ge2m^{1+2\theta}/C^2$ ([[S35512]]), a positive answer to [[S34138]] that does not involve $\gamma(m,m)$. The product of pair decompositions has $d_{12}=2$ but $\frac{m^3}8$ terms; [[S35504]] shows it is optimal among decompositions with $d_{12}\le2$, and that decompositions with $O(m)$ terms need RMS projected dimension $\Omega(m)$.

## Evidence

`attacks/round53-pg/09-superlinear-third-layer.md`, Sections 1.5 (T3) and 1.7.

## History

- 2026-11-22 created in round 53 by line 09.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
