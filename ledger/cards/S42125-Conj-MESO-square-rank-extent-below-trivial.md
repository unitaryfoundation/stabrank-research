---
id: S42125
aliases: [S42125]
kind: conjecture
title: Conj MESO - n-qubit vectors of stabilizer rank at most n^(2-eps) have extent at most 2^(C n^(1-eps))
status: stated
priority: high
date: 2026-12-02
round: attacks/auto-S39565-square-rank
uses: [S0001, S2301]
related: [S39565, S42124, S41162]
proofs: []
referees: []
superseded_by:
tags: [extent, rank-extent, sinha-lovitz, conjecture, open]
lean:
statement_sha: 08036a851fb95078
---

## Statement

There are constants $\epsilon\in(0,1)$ and $C>0$ such that for every $n\ge1$, every nonzero $|u\rangle\in(\mathbb C^2)^{\otimes n}$ with $\chi(|u\rangle)\le n^{2-\epsilon}$ satisfies $\xi(|u\rangle)\le2^{Cn^{1-\epsilon}}\||u\rangle\|^2$, with $\xi$ the stabilizer extent of [[S2301]].

## Description

The rank-extent conjecture [[S39565]] restricted to vectors whose stabilizer rank is a little below the square of their number of qubits. It is equivalent to [[S39565]]: it implies it with any $\gamma>(1-\epsilon)/(2-\epsilon)$ through the square-rank transfer [[S42124]] ([[S42126]]), and [[S39565]] with exponent $\gamma$ implies it with $\epsilon=(1-2\gamma)/(1-\gamma)$ ([[S42127]]). So it is not a weaker target; it says where the difficulty sits.

What is known in this regime. The trivial bound is $\xi\le2^n$ ([[S2300]](1)). [[S2301]] gives $\log_2\xi=O(n^{1-\epsilon/2}\sqrt{\log n})$. The conjecture asks for exponent $1-\epsilon$. For rank $k$ this concerns about $\sqrt k$ qubits, far fewer than the $O(k\log k)$ qubits to which [[S41162]](3a) reduces the general case; the number of $n$-qubit stabilizer states $2^{n^2/2+O(n)}$ is $2^{O(k)}$, and bounds that depend on $n$ can compete with bounds that depend on the rank.

## Evidence

`attacks/auto-S39565-square-rank/01-square-rank-transfer.md`, section "The square-rank conjecture MESO".

## History

- 2026-12-02 stated by agent C (claim S39565, PR 20).
