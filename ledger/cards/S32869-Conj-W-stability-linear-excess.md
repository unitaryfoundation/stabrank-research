---
id: S32869
aliases: [S32869]
kind: conjecture
title: W-stability at linear excess - decompositions of W_m with at most (1/2 + eps) m terms contain beta m terms of bounded support dimension
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S32865, S32870, S0030]
proofs: []
referees: []
superseded_by:
tags: [W-state, structure, stability, open]
lean:
statement_sha: bb38d24139c74d43
---

## Statement

There are $\epsilon>0$, $\beta>0$, $w\in\mathbb N$ and $m_0$ such that for every $m\ge m_0$, every set $S$ of stabilizer states on $m$ qubits with $W_m\in\operatorname{span}S$ and $|S|\le(\frac12+\epsilon)m$ contains at least $\beta m$ states whose support is an affine subspace of dimension at most $w$.

## Description

The linear-excess form of [[S32865]], strictly stronger. It gives the slope bound $\liminf\chi(D^n_2)/n\ge\frac12+\min(\epsilon,\beta2^{-w-2})$ ([[S32870]]). Its contrapositive: some family of decompositions of $W_m$ with $(\frac12+\epsilon_m)m$ terms, $\epsilon_m\to0$ arbitrarily slowly, uses only $o(m)$ terms of each bounded dimension. The $W_4$-block decompositions show $w\ge3$ is needed.

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Sections 1.5 and 2.

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
