---
id: S35656
aliases: [S35656]
kind: conjecture
title: UDmin - in every decomposition of D^n_3 every triple lies in some term of support dimension at most C |T|^gamma
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S35651, S35657, S35659, S35650, S35655]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, dimension, open]
lean:
statement_sha: ae2fe220a0b7e828
---

## Statement

UDmin$(\gamma,C)$: there is $n_0$ such that for every $n\ge n_0$, every finite set $T$ of odd stabilizer states with $\delta_{n,3}=\sum_{t\in T}c_tt$ (all $c_t\ne0$), and every $3$-set $\tau$, some $t\in T$ has $\mathbf 1_\tau\in\mathrm{supp}\,t$ and $\dim\mathrm{supp}\,t\le C|T|^\gamma$.

## Description

The padding-immune universal form of the face-dimension target [[S35651]]: padding [[S35650]] only adds terms, so it cannot violate a statement asking for one low covering term per triple. The natural uncertainty scale is $\gamma=\frac12$ with a logarithm. It implies the existential form [[S35657]] and hence, for $\gamma<\frac23$, a superlinear third layer; by [[S35659]] it also forces every triple to be covered more than $K/(C(2K)^\gamma+1)$ times in every decomposition with $K$ terms (lifts, [[S35655]]), and it forces $\Lambda_3$-avoiding decompositions of $\mathbf 1_E$ to have $\ge((n-1)/C)^{1/\gamma}-2$ terms. So it is a genuine strengthening of the third-layer question, not a lever.

## Evidence

`attacks/round53-pg/13-giant-web-adversary.md`, Section 1.3.

## History

- 2026-11-22 created in round 53 by line 13.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
