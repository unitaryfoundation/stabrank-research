---
id: S40451
aliases: [S40451]
kind: proposition
title: minimal zero-sum connectivity and dimension stability (NORM-BASED) - every minimal L-term zero-sum is delta-connected with MST_delta(Z) <= L H^(0)_L h(L-1) and max dimension spread at most that bound
status: deprecated
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S36660, S36780, S36820, S37300]
assumes: []
concludes: []
related: [S37382, S37383, S33375, S35820]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: []
superseded_by: S40525
tags: [Lagrangian-distance, closure, spanning-tree, structure, zero-sum, NORM-BASED]
lean:
statement_sha: 3c1c58646faa5a8a
---

## Statement

Let $(Z,c)$ be a minimal zero-sum of $L=|Z|\ge2$ stabilizer states on $N_q$ qubits (that is, $\sum_{w\in Z}c_ww=0$, all $c_w\ne0$, and no proper nonempty subset of $Z$ sums to $0$). Put $H^{(0)}_L=\lfloor\Lambda(L)+\log_2L\rfloor-3$ ($\Lambda$ of [[S36660]]) and $h(m)=\sum_{i=1}^m\frac1i$.
(a) For every $u\in Z$ and every integer $\rho\ge0$ with $N=B(u,\rho)\subsetneq Z$, some $v\in Z$ satisfies $\rho<\delta(u,v)\le\rho+H^{(0)}_L$ (with no dimension or budget condition).
(b) Every connected component $C$ of the graph $\mathcal G_t$ ($\delta\le t$) on $Z$ with $C\subsetneq Z$ satisfies $|C|\ge\lfloor t/H^{(0)}_L\rfloor+1$; hence $\mathcal G_{(L-1)H^{(0)}_L}$ is connected on $Z$, and $\mathrm{MST}_\delta(Z)\le L\,H^{(0)}_L\,h(L-1)$.
(c) Consequently, for all $u,w\in Z$, $|d_u-d_w|\le\delta(u,w)\le L\,H^{(0)}_L\,h(L-1)$.

## Description

Budget-free counterpart of [[S37382]] and [[S37383]] for minimal linear dependencies among stabilizer states. Proof: send $u$ to a full-support state by a Clifford unitary ([[S37300]] with $B'=\emptyset$); because $\sum_Zc_ww=0$ holds on all of $\mathbb F_2^{N_q}$ (not just $Y_B$), Lemma Q ([[S36820]]) applies directly on $W=\mathbb F_2^{N_q}$ with no codimension-$2$ face step and no extension/budget condition, forcing a term in $(\rho,\rho+H^{(0)}_L]$ whenever $B(u,\rho)\subsetneq Z$. Every proper $\mathcal G_t$-component therefore grows linearly at rate $1/H^{(0)}_L$ without admissibility induction, and Kruskal's identity yields $\mathrm{MST}_\delta(Z)\le LH^{(0)}_Lh(L-1)$. In particular, a small minimal zero-sum on a slice (such as $\langle e_j|_B$ of a product decomposition of $W_m\otimes W_m$, [[S33375]]) cannot mix high-dimension and low-dimension terms, though high-dimension terms can still cancel among themselves via $CZ$-twisted splits. NORM-BASED through [[S36820]] / [[S2303]].

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.10 (Proposition 1.13).

## History

- 2026-11-25 created in round 62 by line 02.
