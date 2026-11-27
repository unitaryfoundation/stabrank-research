---
id: S32865
aliases: [S32865]
kind: conjecture
title: W-stability - near-optimal decompositions of W_m (excess K) contain linearly many terms of bounded support dimension
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S0030, S0031, S32868, S32869]
proofs: []
referees: []
superseded_by:
tags: [W-state, structure, stability, open]
lean:
statement_sha: 7ed16c4f3f3bc0e4
---

## Statement

For every integer $K\ge0$ there are $\beta>0$, $w\in\mathbb N$ and $m_0$ such that for every $m\ge m_0$, every set $S$ of stabilizer states on $m$ qubits with $W_m\in\operatorname{span}S$ and $|S|\le\frac m2+K$ contains at least $\beta m$ states whose support is an affine subspace of dimension at most $w$.

## Description

A stability form of $\chi(W_m)=\lceil m/2\rceil$ ([[S0030]]): decompositions within $K$ of optimal must be built in good part from bounded-size pieces, as the pairings and the $W_4$-blocks are. It is a statement about the $W$ state alone, where the peel [[S0031]] and the dual certificates are available. It implies $\chi(D^n_2)-\frac n2\to\infty$ ([[S32868]]), because a slice $x_i=1$ of a decomposition of $\delta_{n,2}$ is a decomposition of $W_{n-1}$ while the cuts of $\delta_{n,2}$ make low-dimensional terms rare ([[S32863]]). The linear-excess form is [[S32869]].

Calibration: the block decompositions of $W_{4k}$ by two full-support terms on each odd coset $O_B$ (Example W4 of `writeup/wstate/main.tex`) have all terms of dimension $3$, so $w\ge3$ is necessary. Weaker forms suffice for [[S32868]]: $w=w(m)$ with $\beta m2^{-w(m)}\to\infty$, and span dimension in place of support dimension. A counterexample to [[S32866]] would produce near-optimal decompositions of $W_{n-1}$ in which all but $O(\sqrt n)$ terms have dimension $\ge\frac12\log_2n$.

## Evidence

`attacks/round52-first-rungs/03-d2-slope.md`, Sections 1.5 and 2.

## History

- 2026-11-21 created in round 52 by line 03.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
