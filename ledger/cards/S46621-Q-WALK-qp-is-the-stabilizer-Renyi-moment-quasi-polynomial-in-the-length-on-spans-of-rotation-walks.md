---
id: S46621
aliases: [S46621]
kind: question
title: Q WALK_qp - is the stabilizer Renyi moment quasi-polynomial in the length on spans of Pauli-rotation walks, Psi_2(f) >= A_1^(-1) 2^(-c_1 log2^2 L) with c_1 < 1/(32 log2 15)
status: stated
priority: normal
date: 2026-12-07
round: attacks/auto-S42226-walk-reduction
uses: [S41400, S46060]
related: [S42226, S46620, S42229]
proofs: []
referees: []
superseded_by:
tags: [stabilizer-renyi, rotation-walks, question, open]
lean:
statement_sha: 42850b8d71609ec7
---

## Statement

Are there constants $A_1\ge1$ and $0<c_1<\frac1{32\log_215}$ such that for every $m\ge1$, every Pauli-rotation walk $\psi_0,\dots,\psi_{L-1}$ on $m$ qubits with $L\ge2$ (as in [[S46060]]: $\psi_0$ a stabilizer state and $\psi_{t+1}=(I-iP_t)\psi_t/\sqrt2$ for Hermitian signed Paulis $P_t$), and every unit vector $f\in\mathrm{span}\{\psi_0,\dots,\psi_{L-1}\}$,
$$\Psi_2(f)\ \ge\ A_1^{-1}\,2^{-c_1\log_2^2L},$$
with $\Psi_2$ the second stabilizer Renyi moment of [[S41400]]?

## Description

**Where it sits.** This is the walk form of SRE_qp ([[S42226]]).
- A positive answer gives S42226 with every $c>4c_1$ (S46622).
- S42226 at constant $c$ gives the same bound here at constant $c$, because a walk of length $L$ has rank at most $L$.

So the two questions are equivalent up to the factor $4$ in the constant. The threshold $\frac1{32\log_215}\approx0.0080$ is a quarter of that of S42226.

**What is known on walks.**
- Commuting walks are lists of full-support phases (S46623).
- Their Gram matrices are Kac-Murdock-Szego matrices plus one rank-two term per loop window (S46624).
- Random rotation walks are well-conditioned ([[S46060]](3)).

## Evidence

`attacks/auto-S42226-walk-reduction/README.md#01-agent-walks`, hypothesis WALK and Theorem A.

## History

- 2026-12-07 stated by agent B (claim S42226, run 95, PR 196).
