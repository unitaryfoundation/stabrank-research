---
id: S35093
aliases: [S35093]
kind: computation
title: check of S33501 on at most 5 qubits - three stabilizer states spanning a point have least dimension <= 2, spanning a line <= 3, both attained
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001]
assumes: []
concludes: []
related: [S33501, S33503, S33504, S35091]
proofs: [attacks/round52-first-rungs/numerics/NC3-gadgets.md]
referees: []
superseded_by: S35210
tags: [computation, exact, span-gap, cross-check]
lean:
statement_sha: 7d1b352ae15a6b90
---

## Statement

For $n\in\{3,4,5\}$, if $\delta_0\in\operatorname{span}\{t_1,t_2,t_3\}$ for stabilizer states $t_j$ on $n$ qubits with all three coefficients nonzero, then $\min_j\dim A_{t_j}\le2$; if $\delta_0+\delta_{e_1}\in\operatorname{span}\{t_1,t_2,t_3\}$ with all coefficients nonzero, then $\min_j\dim A_{t_j}\le3$. Both bounds are attained for each such $n$.

## Description

A computational cross-check of the gap $F(3)=2$ of [[S33501]] (and of Corollary 5 of line 29: no point in the span of three states of dimension $\ge3$, no line in the span of three of dimension $\ge4$), which the main theorem [[S33504]] rests on. Method (NC3 file, Section 3.2): the first state runs over orbit representatives of the stabilizer of the target in the Clifford group ($GL_n(\mathbb F_2)$ and the diagonal Cliffords for the point; for the line those fixing $\{0,e_1\}$, the translation by $e_1$, and the diagonal Cliffords with no $i^{x_1}$ factor), the second over all $1080$, $36720$, $2423520$ stabilizer states, and the third is found by the pivot method over $\mathbb Z[i]$. Numbers of spans found (with repetitions over representatives): point $1399$, $4037$, $13381$; line $7502$, $26706$, $103640$. Consistent with the extremal example $\delta_{00}=\frac12(\mathbf 1+(-1)^{y_1y_2+y_1+y_2})$ and its line version.

## Evidence

`attacks/round52-first-rungs/numerics/NC3-gadgets.md` Section 3.2; `numerics/nc3_chain.cpp` mode `fcheck`; log `numerics/logs/nc3_fcheck.log` (128 s on 16 threads).

## History

- 2026-11-22 created in round 52 by numerics task NC3.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S35210 (referee).
