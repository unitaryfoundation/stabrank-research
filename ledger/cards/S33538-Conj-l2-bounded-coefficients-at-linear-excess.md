---
id: S33538
aliases: [S33538]
kind: conjecture
title: Conj L2 at linear excess - decompositions of W_m with at most (1/2 + eps) m terms have a representation with normalized coefficients of bounded l2 norm
status: refuted
priority: high
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S33122, S33536, S33537, S33531, S33127]
proofs: []
referees: []
superseded_by:
tags: [W-state, stability, norm-based, open]
lean:
statement_sha: bdd3acbd17a784fa
---

## Statement

There are $C$, $\epsilon>0$ and $m_0$ such that for $m\ge m_0$ every set $S$ of stabilizer states on $m$ qubits with $|S|\le(\frac12+\epsilon)m$ and $W_m\in\operatorname{span}S$ admits coefficients with $W_m/\|W_m\|=\sum_{t\in S}\hat c_t\,t/\|t\|$ and $\sum_t|\hat c_t|^2\le C$.

## Description

The linear-excess $\ell^2$ form of W-stability. By [[S33536]](b) it implies the mass form WM ([[S33122]]), hence R1 and R2 ([[S33127]]). It implies [[S33537]] for every fixed $K$ (with the same $C$). Known families satisfy it with $C\le2$. NORM-BASED.

## Evidence

`attacks/round52-first-rungs/30-adaptive-w-stability.md`, Sections 1.8 and 2.

## History

- 2026-11-22 created in round 52 (wave 3) by line 30.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refuted: see S33680.
