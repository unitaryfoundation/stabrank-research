---
id: S40450
aliases: [S40450]
kind: proposition
title: total-qubit certificate ceiling for multi-block and direct-Dicke R5 descents - capped at O(n_0^(4/3)) under Lambda(K) = K^(1/2+o(1)), and k-partite support induction stays above k/2 even at lambda = 0
status: deprecated
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36820, S40444, S40445]
assumes: []
concludes: []
related: [S37742, S37853, S35211, S35352, S40443, S40447, S0622]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: []
superseded_by: S40524
tags: [Dicke, W-state, barrier, ceiling, descent, support-rank, general-k]
lean:
statement_sha: a1653f3d707e675a
---

## Statement

(a) Let $\phi_0,\phi_1,\dots,\phi_s$ be vectors on $n_0>n_1>\dots>n_s\ge0$ qubits with $n_{i+1}\le n_i-2$, $K_i=\chi(\phi_i)$, and $K_i\ge G_i+K_{i+1}$ for integers $G_i\ge0$ ($0\le i<s$). Suppose $G_i<\frac{n_i}{4F(K_i)}+1$ for every $i$ with $G_i\ge1$, where $F(N)\ge aN^\lambda$ for all $N\ge1$ ($a>0$, $0\le\lambda\le1$). Then
$$\sum_{i=0}^{s-1}G_i\ \le\ \max\!\left((1+\lambda)n_0,\ \left(\frac{(1+\lambda)n_0^2}{4a}\right)^{\frac1{1+\lambda}}\right).$$
In particular, if each $G_i=|S_{k_i}|$ is certified by Theorem CC ([[S37384]], [[S40444]], or [[S40445]]) using $\Lambda$ of [[S36820]] ($a=24$, $\lambda=\frac12$), then $\sum_iG_i\le\max(\frac32n_0,\frac1{16}n_0^{4/3})$.
(b) With a hypothetical Lemma Q threshold $F(N)=N^{\lambda+o(1)}$ ($0\le\lambda\le\frac12$), the $k$-partite support-rank induction of [[S40443]] yields $S_k(K)\le K^{k/e_k(\lambda)+o(1)}$ with $e_1(\lambda)=1$ and $e_k(\lambda)=\frac{2+e_{k-1}(\lambda)}{2+\lambda}\uparrow\frac2{1+\lambda}$; even at $\lambda=0$ this gives $\beta_k=\frac{k}{2-2^{1-k}}>\frac k2$ for every $k\ge2$ (e.g. $\beta_2=\frac43$, $\beta_3=\frac{12}{7}>\frac32$), never reaching [[S35211]] or [[S35352]].

## Description

Extends the single-block certificate ceiling [[S37853]] to arbitrary total-qubit, multi-block, and direct-$D^n_k$ R5 descents (such as [[S40444]] and [[S40445]]) and records the corresponding exponent ceiling for support-rank induction. Proof of (a): drop $G_i=0$ stages, put $S_i=\sum_{j\ge i}G_j\le K_i$, and sum the convexity bound $S_i^{1+\lambda}-S_{i+1}^{1+\lambda}\le(1+\lambda)S_i^\lambda G_i$ over at most $n_0/2$ stages verbatim as in [[S37853]]. Shows that [[S40447]] ($\chi(W_m^{\otimes J})\ge(Jm)^{4/3-o(1)}$ and $\chi(D^n_k)\ge n^{4/3-o(1)}$) saturates the global $n_0^{4/3}$ exponent ceiling of all Round-56 Theorem CC R5 descents, and that [[S35211]] / [[S35352]] / [[S0622]] require mechanisms beyond single-Pauli Theorem CC certificates even under polylogarithmic $\Lambda$. Non-NORM-BASED (a barrier on certified arguments).

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.9 (Proposition 1.12).

## History

- 2026-11-25 created in round 62 by line 02.
