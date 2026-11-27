---
id: S33123
aliases: [S33123]
kind: conjecture
title: W-mass stability at bounded excess - families spanning W_m with at most m/2 + K stabilizer states have sum of 2^(-support dimension) tending to infinity
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S32865, S33122, S33128, S0030]
proofs: []
referees: []
superseded_by:
tags: [W-state, structure, stability, open]
lean:
statement_sha: dfa4fdac6decfa03
---

## Statement

For every integer $K\ge0$,
$$\min\Bigl\{\sum_{t\in S}2^{-\dim\operatorname{supp}t}\ :\ S\text{ a family of stabilizer states on }m\text{ qubits},\ W_m\in\operatorname{span}S,\ |S|\le\tfrac m2+K\Bigr\}\ \longrightarrow\ \infty\qquad(m\to\infty).$$

## Description

The bounded-excess mass form of $W$-stability. [[S32865]] implies it, since $\beta_Km2^{-w_K}\to\infty$ ([[S33125]]). It gives $\chi(\phi\otimes W_b)-\frac b2\to\infty$ for every non-stabilizer qubit $\phi$, hence $\gamma(3,b)-\frac b2\to\infty$ and $\chi(D^n_2)-\frac n2\to\infty$ ([[S33128]]). (The minimum exists: up to scalars there are finitely many stabilizer states, and repetitions only add mass, so it is a minimum over finitely many sets.)

## Evidence

`attacks/round52-first-rungs/13-magic-qubit-W.md`, Sections 1.6 and 2 (O1).

## History

- 2026-11-21 created in round 52 by line 13.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
