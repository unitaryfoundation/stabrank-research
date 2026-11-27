---
id: S40524
aliases: [S40524]
kind: proposition
title: total-qubit certificate ceiling for multi-block and direct-Dicke R5 descents (corrected) - capped at O(n_0^(4/3)) under Lambda(K) = K^(1/2+o(1)), and k-partite support induction exponent stays above k/2 even at lambda = 0
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S35340, S36820, S37384, S40443, S40521, S40522]
assumes: []
concludes: []
related: [S37742, S37853, S37880, S35211, S35352, S40444, S40445, S40447, S40450, S0622]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md, attacks/round62-dicke-beyond-32-25/04-referee-02.md]
referees: []
superseded_by:
tags: [Dicke, W-state, barrier, ceiling, descent, support-rank, general-k]
lean:
statement_sha: 11c7bd685487487f
---

## Statement

(a) Let $\phi_0,\phi_1,\dots,\phi_s$ be vectors on $n_0>n_1>\dots>n_s\ge0$ qubits with $n_{i+1}\le n_i-2$, $K_i=\chi(\phi_i)$, and $K_i\ge G_i+K_{i+1}$ for integers $G_i\ge0$ ($0\le i<s$). Suppose $G_i<\frac{n_i}{4F(K_i)}+1$ for every $i$ with $G_i\ge1$, where $F(N)\ge aN^\lambda$ for all $N\ge1$ ($a>0$, $0\le\lambda\le1$). Then
$$\sum_{i=0}^{s-1}G_i\ \le\ \max\!\left((1+\lambda)n_0,\ \left(\frac{(1+\lambda)n_0^2}{4a}\right)^{\frac1{1+\lambda}}\right).$$
In particular, if at every stage $i$ with $G_i\ge1$ either $G_i=1$ or $G_i=k_i+1$ ($k_i\ge1$) is certified by Theorem CC ([[S37384]], [[S40521]](c), or [[S40522]](b)) at a threshold computed from some $K'_i\ge K_i$ using $\Lambda$ of [[S36820]] ($a=24$, $\lambda=\frac12$), then $\sum_{i=0}^{s-1}G_i\le\max(\frac32n_0,\frac1{16}n_0^{4/3})$.
(b) If Lemma Q ([[S36820]]) held with a nondecreasing threshold $F(N)\ge8$ satisfying $F(N)\le N^{\lambda+o(1)}$ ($0\le\lambda\le\frac12$), then substituting $F$ for $\Lambda$ in [[S37384]] and the $k$-partite support-rank induction of [[S40443]] would yield $S_k(K)\le K^{k/e_k(\lambda)+o(1)}$ with $e_1(\lambda)=1$ and $e_k(\lambda)=\frac{2+e_{k-1}(\lambda)}{2+\lambda}\uparrow\frac2{1+\lambda}$; even at $\lambda=0$, the resulting upper-bound exponent is $\frac{k}{e_k(0)}=\frac{k}{2-2^{1-k}}>\frac k2$ for every $k\ge2$ (e.g. $\frac43$ at $k=2$, $\frac{12}{7}>\frac32$ at $k=3$), which does not reach the thresholds of [[S35211]] ($\beta_3<\frac32$) or [[S35352]] ($\beta_k<\frac k2$).

## Description

Corrected Statement and scope clarification of [[S40450]] (`04-referee-02.md` §2.9): (1) replaces the undefined notation $G_i=|S_{k_i}|$ in (a) with explicit $G_i=1$ or $G_i=k_i+1$ certified by [[S37384]] / [[S40521]](c) / [[S40522]](b) (adding [[S37384]], [[S35340]], [[S40443]] to `uses`); (2) in (b), makes the monotonicity/lower-bound hypotheses on $F$ explicit and distinguishes the induction's upper-bound exponent $k/e_k(0)$ from the true support-rank exponent $\beta_k$ of [[S35340]].

Scope note: Prim-based Theorem CC certificates still obey $G_i<\frac{n_i}{4\Lambda(K_i)}+1$ even if Lemma P ([[S37381]]) is replaced by sign-refined Lemma P ([[S37880]]), because Prim's tree weight $\Gamma_k\ge3k\Lambda(K_i)$ already caps $k<n_i/(3\Lambda(K_i))$ before any sign cost. However, this ceiling does NOT rule out (i) non-Prim cluster mechanisms finding $k\gg n_i/\Lambda(K_i)$ terms of $\mathrm{MST}_\delta\le n_i-6$ combined with [[S37880]], nor (ii) multi-Pauli or non-R5 moves. Non-NORM-BASED.

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.9 (Proposition 1.12); referee verification and Statement fixes in `attacks/round62-dicke-beyond-32-25/04-referee-02.md`, Section 2.9.

## History

- 2026-11-25 created in round 62 by referee 04, superseding [[S40450]] (fixed Statement notation in (a), distinguished induction bound $k/e_k(0)$ from true $\beta_k$ in (b), completed `uses`, clarified scope vs [[S37880]]).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
