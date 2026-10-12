---
id: S1742
aliases: [S1742]
kind: computation
title: at (7,2) no five-term decomposition has two terms inside a coordinate side x_i = 1 (profile E0) - exact lift of the unique D^6_2 decomposition with a same-flat rank-2 residual test
status: proved
priority: high
date: 2026-10-10
round: attacks/round30-structure
uses: [S0001, S0004, S0316, S0328, S0371, S0373, S1180, S1740]
assumes: []
concludes: []
related: [S1181, S1624, S0722, S0185]
proofs: [attacks/round30-structure/07-chi-D72-finish.md, scripts/r30_07_e0.py]
referees: []
superseded_by:
tags: [Dicke, slice-and-lift, computation, exact-values]
---

## Statement

On $\mathbb F_2^7$ there is no decomposition $\mathbf 1_{\Lambda_2}=\sum_{j\le5}c_js_j$ into stabilizer states with two of the $s_j$ supported inside a coordinate hyperplane $\{x_i=1\}$.

## Description

Route 29's profile E0. By [[S1740]] the two inside terms are the top class, on one flat $A\subseteq\{x_i=1\}$, and the other three restrict to $\{x_i=0\}$ as the unique optimal decomposition $D^6_2=\frac12u_6-\frac12v_6-\delta_{1^6}$ ([[S0371]]). By the slice lemma ([[S0373]]) each of those three terms is $|0\rangle s+|1\rangle\mu Ps$ ($P$ a 6-qubit Pauli moving the parity, $\mu\in\mu_4\cup\{0\}$), 129 options each; for every triple the residual $R=W_6-\sum c_j\mu_jP_js_j$ on the 32 points of $E\cap\{x_7=1\}$ ($i=7$ by symmetry) must lie in the span of two stabilizer states supported on one flat containing $\mathrm{supp}\,R$. All $129^3=2{,}146{,}689$ triples, reduced by the 1,440 elements of $S_6\times$conjugation (which fix the three restricted states and $W_6$) to 8,280 orbit representatives, were decided exactly: classes of the candidate states in $\mathbb C^{32}/\mathrm{span}(R)$ compared through three random functionals modulo the prime $7\cdot2^{26}+1$ (a true pair always collides), every collision re-solved over $\mathbb Q(i)$. No pair, no rank-1 residual. Controls: a planted same-flat depth-3 pair is recovered (15 pairs, identical with the plain 32-dimensional test and with a test modulo $10^9+9$); 52 representatives re-run with the unrestricted rank-$\le2$ test over all 2,423,520 states: no hit.

## Evidence

`scripts/r30_07_e0.py` modes `e0` (box logs `~/stabrank-research/logs/r30_07_e0_{0..5}.log`, six parts of 1,380 representatives), `ctrl` (`r30_07_e0_ctrl4.log`), the unrestricted sample `R07_GENERAL=1 ... e0 3 160` (`r30_07_e0_general.log`). Route file Sections 5 and 6.2.

## History

- 2026-10-10 created in round 30 by route 07.
