---
id: S42122
aliases: [S42122]
kind: conjecture
title: Conj - rank-extent of degree 16, xi(v) <= A k^16 ||v||^2 whenever chi(v) <= k
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S39565-dual-witness
uses: [S0001, S2301]
related: [S42120, S39565, S41810]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, conjecture, open]
lean:
statement_sha: a085c7e29350d920
---

## Statement

There is a constant $A\ge1$ such that every nonzero vector $|v\rangle\in(\mathbb C^2)^{\otimes n}$, for every $n\ge1$, with $\chi(|v\rangle)\le k$ satisfies $\xi(|v\rangle)\le Ak^{16}\||v\rangle\|^2$, with $\xi$ the stabilizer extent of [[S2301]].

## Description

The positive answer to [[S42120]] with exponent 16. The exponent is the largest integer below $\log_2(4-2\sqrt2)/0.014=16.317\ldots$, so this is the weakest polynomial rank-extent bound of integer degree that settles the exact goal [[S41810]] ([[S42123]]). Known lower bound on the optimal degree: $0.576$ ([[S0006]] with $\xi(T^{\otimes n})$), so the conjecture leaves a wide margin.

## Evidence

`attacks/auto-S39565-dual-witness/01-polynomial-rank-extent.md`, Theorem 3.

## History

- 2026-12-02 stated by agent C (claim S39565).
