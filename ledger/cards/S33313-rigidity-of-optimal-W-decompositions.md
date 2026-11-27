---
id: S33313
aliases: [S33313]
kind: theorem
title: rigidity of optimal decompositions of W_m - no coordinate direction, no one-qubit factor other than |0>, pair directions only as equal-valued lines
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030, S33312]
related: [S0031, S32865, S33314]
proofs: [attacks/round52-first-rungs/16-w-stability-local-counting.md]
referees: [attacks/round52-first-rungs/24-referee-16.md]
superseded_by:
tags: [W-state, structure, exact-values]
lean:
statement_sha: 8494f8e9cd01651e
---

## Statement

Let $\{s_1,\dots,s_r\}$ be stabilizer states on $m$ qubits with $r=\lceil m/2\rceil$ and $W_m\in\operatorname{span}\{s_j\}$. Then for every $j$, with $A_j$ the support and $V_j$ the direction space of $s_j$: (i) $e_i\notin V_j$ for every $i$; (ii) no qubit of $s_j$ factors off as $|\pm\rangle$ or $|\pm i\rangle$, and if $m$ is even none factors off as $|1\rangle$; (iii) if $m$ is even, for every pair $\{i,k\}$ the span of the columns of $s_j$ on the qubits $i,k$ is $\mathbb C^4$ or contains $|00\rangle$ or $|01\rangle+|10\rangle$; (iv) if $m$ is even and $e_i+e_k\in V_j$, then $e_i,e_k\in A_j$ and $s_j(e_i)=s_j(e_k)$.

## Description

Theorem 4 of the route file: [[S33312]] at excess $0$. Checked on the pairings, the $W_4$-blocks and $W_3=\mathbf 1_{O_3}-\delta_{111}$. In the peel of [[S0030]] the branches where a coefficient can cancel come from stabilizers with $X$-part of weight $1$ or $2$; at excess $0$ the first never occurs and the second only as a pair-like line with equal end values. The statements are local and hold vacuously for terms without low-weight directions or stabilizers, so they do not by themselves give W-stability ([[S32865]]); within the class of terms whose directions are spanned by weight-$\le2$ vectors they classify the terms ([[S33314]]).

## Evidence

`attacks/round52-first-rungs/16-w-stability-local-counting.md`, Section 1.6.

## History

- 2026-11-21 created in round 52 (wave 2b) by line 16.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/24-referee-16.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
