---
id: S32807
aliases: [S32807]
kind: question
title: pure case - does a sum of N Clifford encoders of the odd 3-qubit space equal to |W_b><W_3| force N >= (1/2 + eps) b?
status: deprecated
priority: normal
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S32801]
related: [S32803, S32805, S0317, S0321]
proofs: []
referees: []
superseded_by: S32940
tags: [W-state, open, lower-bound, entangled-terms]
lean:
statement_sha: 4c818c4b84f0e9dc
---

## Statement

Is there $\varepsilon>0$ such that every decomposition of $\psi_{3,b}=W_3\otimes W_b$ into stabilizer states each of whose reduced states on the three $W_3$ qubits has rank $4$ has at least $(\frac12+\varepsilon)b-O(1)$ terms? Equivalently: if $J_1,\dots,J_N$ are isometries from the odd space $\mathcal O=\operatorname{span}\{|e_1\rangle,|e_2\rangle,|e_3\rangle,|111\rangle\}$ onto $4$-dimensional stabilizer codes in the odd sector of $b$ qubits that map Paulis of $\mathcal O$ to Paulis (Clifford encoders), and $\sum_\nu c_\nu J_\nu=2|W_b\rangle\langle W_3|$ on $\mathcal O$, is $N\ge(\frac12+\varepsilon)b-O(1)$?

## Description

The cleanest test case of [[S32805]]: a positive answer to [[S32805]] implies it (pure decompositions with more than $\delta|T|$ terms of $R$-dimension below $d_0$ are handled by [[S32802]]), a positive answer to [[S32804]] implies it trivially, and it is not known to imply [[S32804]]. Known: $N\ge\lceil b/2\rceil+1$ ([[S0317]]); $N\ne2$ for every $b$ ([[S32803]]); at $b=3$, $N\ge4$ ([[S32803]] and [[S0321]]). Every functional on $L$ is transparent to such terms (they are never annihilated by an $L$-bra), so a proof must work on $R$, with the $N$ codes and their logical Pauli frames.

## Evidence

`attacks/round52-first-rungs/01-lambda3-entangled.md`, Section 2.

## History

- 2026-11-21 created in round 52 by line 01.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S32940 (referee).
