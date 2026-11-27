---
id: S33537
aliases: [S33537]
kind: conjecture
title: Conj L2 at bounded excess - decompositions of W_m with ceil(m/2)+K terms have a representation with normalized coefficients of bounded l2 norm, uniformly in K
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S33230, S33536, S33531, S33532, S33534, S33538]
proofs: []
referees: []
superseded_by:
tags: [W-state, stability, NORM-BASED, open]
lean:
statement_sha: 5a422b83666f44d3
---

## Statement

There is $C$ such that for every $K\ge0$ there is $m_K$ with the following property: for $m\ge m_K$, every set $S$ of stabilizer states on $m$ qubits with $|S|\le\lceil m/2\rceil+K$ and $W_m\in\operatorname{span}S$ admits coefficients with $W_m/\|W_m\|=\sum_{t\in S}\hat c_t\,t/\|t\|$ and $\sum_t|\hat c_t|^2\le C$.

## Description

The bounded-excess $\ell^2$ form of W-stability; by [[S33536]](a) it implies [[S33230]]. Its case $K=0$ (L2$_0$: every optimal decomposition, whose representation is unique, has $\|\hat c\|_2^2\le C$) would give $\mathrm{ex}_w(m)\ge1$ at a constant $w$, improving the threshold $2\log_2m$ of [[S33532]]; it holds with $C=2$ when every term has at most $2^{D/2-1}$ non-orthogonal partners and low terms are pairwise orthogonal (proof of [[S33532]]), so the open case is optimal decompositions with hubs. Calibration: pairings and $W_4$-blocks $C=1$, the $5$-gadget families $C\to2$. A counterexample needs near-optimal decompositions with heavy cancellation, $\|\hat c\|_2\to\infty$; by [[S33531]](iii) every all-high-dimensional decomposition has this. At $K\ge1$ the Gram matrix may be badly conditioned while this holds ([[S33534]]), which is why the statement is about coefficients.

## Evidence

`attacks/round52-first-rungs/30-adaptive-w-stability.md`, Sections 1.8 and 2.

## History

- 2026-11-22 created in round 52 (wave 3) by line 30.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
