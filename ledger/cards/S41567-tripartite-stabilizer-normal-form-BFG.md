---
id: S41567
aliases: [S41567]
kind: theorem
title: tripartite stabilizer normal form (Bravyi-Fattal-Gottesman) - local Cliffords bring a three-register stabilizer state to EPR pairs, GHZ states and local qubits
status: proved
priority: normal
date: 2026-11-26
round: literature
uses: [S0001]
related: [S41568]
proofs: ["literature: Bravyi, Fattal, Gottesman, GHZ extraction yield for multipartite stabilizer states, J. Math. Phys. 47, 062106 (2006), Section VI, Theorem 5; arXiv:quant-ph/0504208"]
referees: []
superseded_by:
tags: [literature, stabilizer-states, tripartite, round64]
lean:
statement_sha: 73a7bac7b0f6cceb
---

## Statement

Let the qubits of an $n$-qubit stabilizer state $s$ be split into three registers $A,B,C$. Then there are Clifford unitaries $U_A,U_B,U_C$, each acting on one register, such that $(U_A\otimes U_B\otimes U_C)s$ is, up to a nonzero scalar and a reordering of the qubits inside each register, a tensor product of two-qubit states $|00\rangle+|11\rangle$ shared by two registers, three-qubit states $|000\rangle+|111\rangle$ with one qubit in each register, and single-qubit states $|0\rangle$.

## Description

Published in 2006 and standard. Carded because [[S41568]] uses it. If the product has $e$ EPR pairs and $g$ GHZ states then $2e+3g\le n$ by counting qubits. No analogue holds for four or more registers, which is why the argument of Liu and Zhou is tripartite.

## Evidence

Literature only. The carding agent did not open the paper: the statement is as cited by Liu and Zhou (`hexagon:2611.01073v1`, page 3) and as recalled. A referee should check the theorem number and that the local operations are Clifford.

## History

- 2026-11-26 card created (literature).
