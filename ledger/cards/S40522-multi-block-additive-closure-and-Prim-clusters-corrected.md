---
id: S40522
aliases: [S40522]
kind: theorem
title: multi-block additive closure and Prim clusters on union_j Y_(B_j) (NORM-BASED, corrected) - budget pi_u^B - (r+1) with r-independent annulus width H_n
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S35820, S36660, S36780, S36820, S37300, S37381]
assumes: []
concludes: []
related: [S37382, S37383, S37384, S40444, S40445, S40446, S40447, S40523, S40524]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md, attacks/round62-dicke-beyond-32-25/04-referee-02.md]
referees: []
superseded_by:
tags: [W-state, tower, product, closure, Lagrangian-distance, cluster, NORM-BASED]
lean:
statement_sha: 3c092b117c4b9c9b
---

## Statement

Let $B=B_1\sqcup\dots\sqcup B_r\subseteq[N_q]$ ($r\ge1$) be pairwise disjoint coordinate blocks, $Y_{\rm all}=\bigcup_{j=1}^r Y_{B_j}$ where $Y_{B_j}=\{x\in\mathbb F_2^{N_q}:|x_{B_j}|\ge2\}$, $\phi:\mathbb F_2^{N_q}\to\mathbb C$ vanishing on $Y_{\rm all}$, and $(T,c)$ a zero-sum free decomposition of $\phi$ with $K=|T|$ terms and nonzero coefficients. Put $\pi_w^B=\dim\pi_B(V_w)$, $B(u,\rho)=\{w\in T:\delta(u,w)\le\rho\}$, $h_s=\sum_{i=1}^s\frac1i$, and $H_n=\lfloor\Lambda(K)+\log_2n\rfloor+1$ ($\Lambda$ of [[S36660]], independent of $r$).
(a) Let $u\in T$, $\rho\ge0$ an integer, $N=B(u,\rho)$, $n=|N|$. If $\mathrm{cd}_u(N)\le\pi_u^B-(r+1)$, then some $v\in T$ satisfies $\rho<\delta(u,v)\le\rho+H_n$.
(b) Let $u\in T$ and $s\ge1$ an integer with $\pi_u^B\ge sH_s(2+2h_s)+s+r$ (implied by $\pi_u^B\ge2sH_s(2+\ln s)+s+r$). Then some Hermitian Pauli operator $Q$ fixing $u$ and at least $s$ further elements of $T$ satisfies $|X(Q)\cap B_{j^*}|\ge2$ for some block $j^*\in\{1,\dots,r\}$.

## Description

Statement-hygiene tightening of [[S40445]]: defines $B(u,\rho)$ and $h_s$ inline so every symbol in the Statement is defined in the Statement or `uses` (per `ledger/TEMPLATE.md`). The proof is independently verified in full in `04-referee-02.md` §2.5, including the $r$-dimensional avoidance obstruction (handled sharply by the $r+1$ margin and pigeonhole on an information set $I'\subseteq I=I_1\sqcup\dots\sqcup I_r$ of $\pi_I(J)$), empty/size-$1$ blocks $I_j$, and the $r$-independence of $H_n$ (each point of $Y^*=\bigcup_j Y_{I_j}$ lies in a single codimension-$2$ face $W_{a,b}$ with $a,b\in I_j$, to which [[S36820]] applies deterministically one face at a time). NORM-BASED through [[S36820]] / [[S2303]].

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.5 (Theorem 1.6); referee verification in `attacks/round62-dicke-beyond-32-25/04-referee-02.md`, Section 2.5.

## History

- 2026-11-25 created in round 62 by referee 04, superseding [[S40445]] (inline definitions of $B(u,\rho)$ and $h_s$).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
