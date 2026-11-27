---
id: S33122
aliases: [S33122]
kind: conjecture
title: W-mass stability (WM) - families spanning W_m with at most (1/2 + eps) m stabilizer states have sum of 2^(-support dimension) at least eta m
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S32869, S32865, S33123, S33127, S0030]
proofs: []
referees: []
superseded_by:
tags: [W-state, structure, stability, open]
lean:
statement_sha: 1e9915bcffd81a5f
---

## Statement

There are $\epsilon>0$, $\eta>0$ and $m_0$ such that for every $m\ge m_0$ and every finite family $S$ of stabilizer states on $m$ qubits with $W_m\in\operatorname{span}S$ and $|S|\le(\frac12+\epsilon)m$,
$$\sum_{t\in S}2^{-\dim\operatorname{supp}t}\ \ge\ \eta\,m .$$

## Description

A mass form of $W$-stability: [[S32869]] implies it with $\eta=\beta2^{-w}$ ([[S33124]]), and it only asks that the low-dimensional terms carry linear total weight $2^{-\dim}$, not that linearly many have bounded dimension. It suffices for everything [[S32869]] was meant for: it gives $\chi(\phi\otimes W_b)\ge(\frac12+\min(\epsilon,\frac\eta{12}))b$ for every non-stabilizer qubit $\phi$, hence $\lambda(3)>\frac12$ and $\liminf\chi(D^n_2)/n>\frac12$ ([[S33127]]). Calibration: pairings have mass $\frac m4$; the $W_4$-blocks (two dimension-$3$ terms per four coordinates) have mass $\frac m{16}$. A counterexample is a family of decompositions with $(\frac12+o(1))m$ terms in which, for every fixed $d$, only $o(m)$ terms have dimension at most $d$: exactly what line 11 of round 52 looks for.

## Evidence

`attacks/round52-first-rungs/13-magic-qubit-W.md`, Sections 1.6 and 2 (O2).

## History

- 2026-11-21 created in round 52 by line 13.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
