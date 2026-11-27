---
id: S38256
aliases: [S38256]
kind: conjecture
title: Conj IR_m - no incoherent re-signing in the tower window - every G-reduced re-signing family of width m for W_m^(x)j with fewer than (1+delta) chi members has a Pauli coherent on more than 5 delta chi of them, while chi < m^(2+eps)
status: stated
priority: parked
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S38255]
assumes: []
concludes: []
related: [S38190, S38257, S38254, S38251, S38252, S38253, S0023]
proofs: []
referees: []
superseded_by:
tags: [W-state, tower, twist, re-signing, incoherence, open]
lean:
statement_sha: cc2fedd65574b78b
---

## Statement

There are $\delta>0$, $\epsilon\in(0,1]$ and $m_0$ such that for every integer $m\ge m_0$, every integer $j$ with $1\le j\le\frac{3\log_2m}{\log_2(1+\delta)}$ and $\Psi=W_m^{\otimes j}$ with $\chi(\Psi)<m^{2+\epsilon}$, every $\mathcal G$-reduced re-signing family $T$ of width $m$ for $\Psi$ (definitions in S38255) with $|T|<(1+\delta)\chi(\Psi)$ admits distinct $j',k\in C$ and a Pauli $Q$ on $R$ with
$$\big|\{t\in T:\ \langle e_{j'}|_Ct\ne0\ne\langle e_k|_Ct,\ \langle e_k|_Ct\parallel Q\langle e_{j'}|_Ct\}\big|\ >\ 5\delta\,\chi(\Psi).$$

## Description

A rigidity statement about near-optimal decompositions of the tower alone: the $m$ slice decompositions of a re-signing family are termwise Pauli re-signings of one another (same frames and coefficients, different signs, S38016(a)); IR$_m$ says that near optimality forces one Pauli to realize the re-signing between some two slices on a constant fraction of the terms. It implies TG$'$ and the goal (S38257). Stronger two-slice form IR (implies IR$_m$): every $\mathcal G$-reduced decomposition of $|{+}\rangle_a\otimes\Psi$ with fewer than $(1+\delta)\chi(\Psi)$ terms has a Pauli coherent on more than $5\delta\chi(\Psi)$ of them (S38254).

Restatement check. (1) Not TG$'$: families may carry arbitrary junk where $|x_C|\ne1$ and need not decompose $W_m\otimes\Psi$; incoherence is assumed, not derived; no implication TG$'\Rightarrow$IR$_m$ is known. (2) Not vacuous: the hypothesis is satisfiable for every $\Psi$, and the conclusion holds automatically (with $Q=I$) when $\sum_t(2^{-r_t}(n_t/m)^2-\frac1m)>5\delta\chi(\Psi)$, $2^{r_t}$ the Schmidt rank across $C|R$; it is a statement about families of mostly highly entangled members. (3) A version uniform over all $\Psi$ (no window) would give TG for all $\Psi$ and $m\ge3$ and so $\chi(T^{\otimes N})\ge2^{\Omega(N)}$; a proof must use the window or the tower. (4) Known risk: sub-sums $\Psi_l$ of a family with extra Pauli symmetries $\mathcal G_l\not\subseteq\mathcal G_\Psi$ can be re-signed blockwise for free; $\mathcal G$-reduction removes only global symmetries. Checked harmless for products $w_l\otimes s''_u$ with $\mathcal G$-reduced $s''_u$, not in general. If this mechanism produces counterexamples in the window, IR$_m$ is false while TG$'$ may still hold; the repair is a canonical choice of optimal decomposition (the reduction S38257 may use any optimal one, e.g. one reduced by every blockwise symmetry). (5) Open below as well as above $m^2$; S37700 already settles the window's complement below $m^{4/3-o(1)}$.

## Evidence

`attacks/round58-tower-growth/01-near-full-rigidity.md`, §2.1 and §2.2.

## History

- 2026-11-23 created in round 58 by line 01 (near-full rigidity).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
