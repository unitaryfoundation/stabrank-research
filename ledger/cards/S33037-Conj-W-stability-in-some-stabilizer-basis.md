---
id: S33037
aliases: [S33037]
kind: conjecture
title: basis-free W-stability WS - every decomposition of W_m with (1/2 + eps) m terms has linear dimension charge sum 2^(-dim) >= beta m in some stabilizer basis
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S32869, S32865, S33036, S33030, S0030]
proofs: []
referees: []
superseded_by:
tags: [W-state, structure, stability, open]
lean:
statement_sha: c264f64c8301b8a8
---

## Statement

For a stabilizer state $v$ on $m$ qubits with Lagrangian $\mathcal L(v)$ and a Lagrangian $\mathcal M\subseteq\mathbb F_2^{2m}$, let $\dim_{\mathcal M}v=m-\dim(\mathcal L(v)\cap\mathcal M)$. There are $\epsilon>0$, $\beta>0$ and $m_0$ such that for every $m\ge m_0$ and every set $S$ of stabilizer states on $m$ qubits with $W_m\in\operatorname{span}S$ and $|S|\le(\frac12+\epsilon)m$ there is a Lagrangian $\mathcal M$ with $\sum_{v\in S}2^{-\dim_{\mathcal M}v}\ge\beta m$.

## Description

$\dim_{\mathcal M}v$ is the support dimension of $v$ in the eigenbasis of $\mathcal M$; for $\mathcal M=\langle Z_1,\dots,Z_m\rangle$ it is the dimension of the support. [[S32869]] implies this statement (computational basis, $\beta2^{-w}$ in place of $\beta$). It is weaker in two ways: the basis may be chosen after seeing $S$, and a linear charge replaces a linear count of terms of bounded dimension. It implies R1 ([[S33036]]), hence R2 and the pure case [[S32940]]. Restricting to sets of $Z$-odd states ($Z_1\cdots Z_mv=-v$) suffices for [[S33036]].

Calibration: the pairings (charge $\frac12$ per term) and the $W_4$-block decompositions (dimension $3$, charge $\frac18$ per term) satisfy it with $\beta=\frac1{16}$. A counterexample is a family of near-optimal decompositions of $W_m$ whose terms have, in every stabilizer basis, total charge $o(m)$; a construction that is high-dimensional only in the computational basis does not refute it.

## Evidence

`attacks/round52-first-rungs/10-reduction-and-pure-case.md`, Sections 2.4 and 3 (O1).

## History

- 2026-11-21 created in round 52 (wave 2) by line 10.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
