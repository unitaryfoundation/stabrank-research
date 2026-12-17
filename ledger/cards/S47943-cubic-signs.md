---
id: S47943
aliases: [S47943]
kind: lemma
title: "The ranks of active parity lists bound the collision probability after a diagonal Clifford"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47942]
assumes: []
concludes: []
related: []
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/COLLISION.md, attacks/auto-S47922-two-sided/verify_collision.py]
referees: []
superseded_by:
tags: [T-state, code, partial-swap]
statement_sha: b6369029c3300b41
---

## Statement

For the matrix and collision probability of [[S47942]], let the binary column cubics sum to $\sum_{j=1}^p v_j^{\otimes 3}$, with all tensor entries included. For uniform $u\in\mathbb F_2^r$, put $I=\{j:v_j\cdot u=1\}$, $d=\dim\operatorname{span}\{v_j:j\in I\}$, $A=\sum_{j\in I}v_jv_j^{\mathsf T}$. Without a swap test or external comparison,
$$
 (3/4)^p\le\mathbb E_u2^{-d}\le\max_C Z\le\mathbb E_u2^{-\operatorname{rank} A}.
$$
All three inequalities are equalities when the $v_j$ are independent.

## Description

The product of phases on the $v_j$ is Clifford equivalent to the initial phase. Independent signs on the phases give the middle lower bound in expectation. For the upper bound the autocorrelation in direction $u$ is that of a quadratic phase with polar matrix $A$. This finite statement uses only the definitions in [[S47942]].

## Evidence

Section 5 of COLLISION.md includes a stronger first term that accounts for zero sums. The verifier checks 392 short lists, including repeated columns.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
