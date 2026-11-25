---
id: S40445
aliases: [S40445]
kind: theorem
title: multi-block additive closure and Prim clusters on union_j Y_(B_j) (NORM-BASED) - budget pi_u^B - (r+1) with r-independent annulus width H_n
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S35820, S36660, S36780, S36820, S37300, S37381]
assumes: []
concludes: []
related: [S37382, S37383, S37384, S40444, S40446, S40447, S40450]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: []
superseded_by: S40522
tags: [W-state, tower, product, closure, Lagrangian-distance, cluster, NORM-BASED]
lean:
statement_sha: b98dd1afd44899f3
---

## Statement

Let $B=B_1\sqcup\dots\sqcup B_r\subseteq[N_q]$ ($r\ge1$) be pairwise disjoint coordinate blocks, $Y_{\rm all}=\bigcup_{j=1}^r Y_{B_j}$ where $Y_{B_j}=\{x\in\mathbb F_2^{N_q}:|x_{B_j}|\ge2\}$, $\phi:\mathbb F_2^{N_q}\to\mathbb C$ vanishing on $Y_{\rm all}$, and $(T,c)$ a zero-sum free decomposition of $\phi$ with $K=|T|$ terms and nonzero coefficients. Put $\pi_w^B=\dim\pi_B(V_w)$ and $H_n=\lfloor\Lambda(K)+\log_2n\rfloor+1$ ($\Lambda$ of [[S36660]], independent of $r$).
(a) Let $u\in T$, $\rho\ge0$ an integer, $N=B(u,\rho)$, $n=|N|$. If $\mathrm{cd}_u(N)\le\pi_u^B-(r+1)$, then some $v\in T$ satisfies $\rho<\delta(u,v)\le\rho+H_n$.
(b) Let $u\in T$ and $s\ge1$ an integer with $\pi_u^B\ge sH_s(2+2h_s)+s+r$ (implied by $\pi_u^B\ge2sH_s(2+\ln s)+s+r$). Then some Hermitian Pauli operator $Q$ fixing $u$ and at least $s$ further elements of $T$ satisfies $|X(Q)\cap B_{j^*}|\ge2$ for some block $j^*\in\{1,\dots,r\}$.

## Description

Simultaneous multi-block upgrade of [[S37382]] and [[S37384]]. Frame change [[S37300]] on an information set $I=I_1\sqcup\dots\sqcup I_r\subseteq B$ of $\pi_B(V_u)$ preserves vanishing on $Y^*=\bigcup_{j=1}^r Y_{I_j}$. Because every point of $Y^*$ lies in a codimension-$2$ face $\{x_a=x_b=1\}$ inside a single block $I_j$, Lemma Q ([[S36820]]) acts with the exact same annulus width $H_n$ as at $r=1$ (no $r$-dependence). For extension, any $(r+1)$-dimensional subspace of $\mathbb F_2^I$ hits a vector of weight $\ge r+1$ in every coset, which by pigeonhole has weight $\ge2$ in some block $I_j$. Similarly, at the end of Prim, $\dim\pi_B(X(G_{S_s}(u)))\ge r+1$ yields a Pauli $Q$ fixing $S_s$ with $|X(Q)\cap B_{j^*}|\ge2$ for some block $B_{j^*}$. Replaces the single-block budget $\pi_u^{B_j}\le m$ by the full multi-block budget $\pi_u^B\le rm$, powering [[S40446]] and [[S40447]]. NORM-BASED through [[S36820]] / [[S2303]].

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.5 (Theorem 1.6).

## History

- 2026-11-25 created in round 62 by line 02.
