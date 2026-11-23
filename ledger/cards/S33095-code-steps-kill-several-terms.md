---
id: S33095
aliases: [S33095]
kind: lemma
title: code steps - k terms with pairwise commuting Lagrangian elements whose X-parts restricted to m qubits form a distance-3 code give |T| >= chi(D^(n-m)_2) + k
status: deprecated
priority: high
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S33093, S33096, S33097, S33098, S32862, S32861, S0031]
proofs: [attacks/round52-first-rungs/12-superadditivity.md]
referees: []
superseded_by: S33190
tags: [Dicke, second-layer, lower-bound, technique, row-step]
lean:
statement_sha: 3b6eaa7ad84c9a44
---

## Statement

Let $T$ be a finite set of stabilizer states on $n$ qubits whose span contains $\delta_n=\sum_{|x|=2}|x\rangle$. Suppose there are $P\subseteq[n]$ with $|P|=m$, distinct $s_1,\dots,s_k\in T$, and Hermitian Pauli operators $\sigma_1,\dots,\sigma_k$, pairwise commuting, with $\sigma_is_i=\pm s_i$ and $X$-parts $u_1,\dots,u_k$, such that every nonzero $u\in\operatorname{span}_{\mathbb F_2}\{u_1,\dots,u_k\}$ has at least three ones in $P$. Then $|T|\ge\chi(D^{n-m}_2)+k$ (with $\chi(D^j_2)=0$ for $j\le1$).

## Description

The map $\Phi=R_P\prod_i\frac12(1-\lambda_i\sigma_i)$, $\lambda_i$ the eigenvalue of $s_i$ and $R_P$ the restriction to $x_P=0$, kills $s_1,\dots,s_k$ and sends stabilizer states to stabilizer states or $0$; expanding the product, every nonidentity summand is a Pauli with $X$-part $u_S$ having three ones in $P$, so it vanishes on $\delta_n$ over the slice, and $\Phi\delta_n=2^{-k}\delta_{n-m}$ exactly. The case $(m,k)=(3,1)$ is [[S33093]]. The rate $k/m$ is bounded by binary codes of distance $3$: $(6,3)$ has rate $\frac12$, the Hamming code $(7,4)$ rate $\frac47$. Unlike the "drop $\ge2$" mechanism (one Pauli in two Lagrangians, route `03` Section 2 item 4), the $k$ terms are killed by $k$ different commuting Paulis. With $P$ a block $B$ of $\delta_{a+b}$ it gives $\chi(D^{a+b}_2)\ge\chi(D^a_2)+k$, $k\le b-\lceil\log_2(b+1)\rceil$. Existence of configurations of rate $>\frac12$ is open ([[S33096]]); it would give R2 ([[S33097]]); at $W_3\otimes W_b$ the analogous high-rate statement fails ([[S33098]]).

## Evidence

`attacks/round52-first-rungs/12-superadditivity.md`, Section 1.6 (Lemma 5) and Section 1.7.

## History

- 2026-11-21 created in round 52 (wave 2) by line 12.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). deprecated in favour of S33190 (referee).
