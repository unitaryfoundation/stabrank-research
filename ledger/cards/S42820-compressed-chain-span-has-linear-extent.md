---
id: S42820
aliases: [S42820]
kind: theorem
title: the compressed chain of S40641 can be chosen so that its span has extent at most (4/3)(L+1) - list-level ill-conditioning without span-level extent
status: proved
priority: normal
date: 2026-12-02
round: attacks/auto-S42216-n-aware-conditioning
uses: [S0001, S3505, S40641]
assumes: []
concludes: []
related: [S42216, S42120, S40640, S2301]
proofs: [attacks/auto-S42216-n-aware-conditioning/05-compressed-chain-span.md]
referees: []
superseded_by:
tags: [extent, gram, conditioning, chain, full-support, rebasis, NORM-BASED]
lean:
statement_sha: ab31b82a97a46479
---

## Statement

Let $L\ge2$ and $n\ge9\log_2(2L)+14$ be integers, and use the notation of [[S40641]]: for linear forms $\ell_1,\dots,\ell_L\in\mathbb F_2^n$, $\psi_0=1$, $\psi_k(x)=\prod_{j\le k}i^{\ell_j(x)}$, $B_k=\psi_{k-1}(-i)^{\ell_k}$, $\Phi=(1,B_1,\dots,B_L)$. There exist $\ell_1,\dots,\ell_L$ such that $\Phi$ has properties (1), (2) and (3) of [[S40641]] and, in addition, every $v\in\mathrm{span}\,\Phi$ satisfies
$$\xi(v)\le\tfrac43(L+1)\,\|v\|^2 .$$
More precisely, $\mathrm{span}\,\Phi\subseteq\mathrm{span}\{u_0,\dots,u_L\}$ with $u_0=1$, $u_k=\psi_{k-1}(-1)^{\ell_k}$ (full-support stabilizer states), and the Gram matrix of the $u_k$ has smallest eigenvalue at least $\frac34$.

## Description

Proof (`05-compressed-chain-span.md`). Since $i^{\ell}$, $(-i)^{\ell}$, $(-1)^{\ell}$ and $1$ are combinations of $[\ell=0]$ and $[\ell=1]$, $\psi_k$ and $B_k$ lie in $\mathrm{span}\{\psi_{k-1},u_k\}$. Then $\overline{u_j}u_k=i^{Q}$, with $Q$ a $\mathbb Z_4$-quadratic. The overlap vanishes when $\ell_k$ is outside the span of the window $\ell_j,\dots,\ell_{k-1}$, and otherwise has modulus at most $2^{-\mathrm{rk}A/2}$ with $A=\sum_{\rm window}\ell\ell^T$ (Gauss sum, [[S3505]]). For random $\ell$'s, the independence and rank-growth estimates of [[S40641]]'s proof make every nonzero overlap at most $\frac1{4L}$. This holds together with S40641's own events, at total failure probability below $1$. Gershgorin and Cauchy-Schwarz finish. NORM-BASED.

What it says. At $n=\lceil s^\alpha\rceil$, $\alpha<\frac12$, the list has $s=L+1>n^2$ terms (the rank regime of [[S42216]]), no heavy Pauli, and $\lambda_{\min}<2^{-(s-1)}$. Yet its span satisfies the conclusion of [[S42216]] with polynomial extent. So [[S40641]] bars list-level leaf tests only: a re-basis inside the span (the orthogonal partner of $\psi_{k-1}$ in each step's one-qubit code) removes the obstruction. It is the analogue for $\mathbb Z_4$ chains of the bound $\tau(V_{d,L})\le s+1$ for the bent chain [[S40640]]. It says nothing about general spans and does not move [[S41800]] or [[S41810]].

## Evidence

`attacks/auto-S42216-n-aware-conditioning/05-compressed-chain-span.md` (Lemmas A-C and the Theorem).

## History

- 2026-12-02 created by agent C (PR 81), status proved, awaiting a fresh referee.
