---
id: S40401
aliases: [S40401]
kind: theorem
title: sign-free and radius-only multi-block additive closure - removes +|N| from S37382 and extends to simultaneous vanishing on J blocks (NORM-BASED)
status: refereed
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S35820, S36330, S36660, S36780, S36820, S37300, S37381, S40400]
assumes: []
concludes: []
related: [S37382, S37383, S37384, S37880, S40402, S40403, S40404]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md]
referees: [attacks/round62-dicke-beyond-32-25/06-referee-01.md]
superseded_by:
tags: [W-state, product, Lagrangian-distance, closure, multi-block, sign-free, NORM-BASED]
lean:
statement_sha: 3c3543c56dc4bde7
---

## Statement

Let $B_1,\dots,B_J$ be pairwise disjoint coordinate sets ($J\ge1$), $B=\bigsqcup_{r=1}^J B_r$, $Y=\bigcup_{r=1}^J Y_{B_r}$, $\phi:\mathbb F_2^{N_q}\to\mathbb C$ with $\phi\equiv0$ on $Y$, and $(T,c)$ a zero-sum-free decomposition of $\phi$ into $K$ stabilizer states with all $c_w\ne0$. Notation of [[S36780]] ($\delta,L_w,V_u$), [[S36660]] ($\Lambda$), $\pi_u^B=\dim\pi_B(V_u)$, $B(u,\rho)=\{w\in T:\delta(u,w)\le\rho\}$, $H_n=\lfloor\Lambda(K)+\log_2n\rfloor+1$, and $\mathrm{cd}^{\pm}(N)=N_q-\dim(\bigcap_{w\in N}L_w)$. Let $u\in T$, $\rho\ge0$ an integer, $N=B(u,\rho)$, and $n=|N|$. If either
(1) $\mathrm{cd}^{\pm}(N)\le\pi_u^B-J-\lfloor\log_2n\rfloor-1$ (for instance $\mathrm{MST}_\delta(Y')\le\pi_u^B-J-\lfloor\log_2n\rfloor-1$ for some finite $Y'\supseteq N$), or
(2) $\rho\le\pi_u^B-J-\lfloor\log_2n\rfloor-2$,
then some $v\in T$ satisfies $\rho<\delta(u,v)\le\rho+H_n$.

## Description

Upgrades Theorem AC ([[S37382]]) in three ways simultaneously: (i) removes the $+|N|$ sign-accounting cost completely by replacing $G_N(u)$ with the sign-free subgroup $G_0=\{Q\in\mathrm{Stab}(u):Qw=\pm w\ \forall w\in N\}$ (codimension $\mathrm{cd}^{\pm}(N)\le\mathrm{MST}_\delta(Y')$), using [[S40400]] on cosets of $X(G_0)$ at a cost of only $\lfloor\log_2n\rfloor+1$ (no $\log\log n$ loss); (ii) supplies a budget-free radius-only form (2), applying [[S40400]] directly to $f=\sum_{w\in N}c_wg_w$ on $\mathbb F_2^{N_q}$ via $|\mathrm{supp}(\widehat f)|\le n\cdot 2^{\rho+1}$; and (iii) extends simultaneously to $J$ disjoint blocks vanishing on $\bigcup_{r=1}^J Y_{B_r}$, raising the budget from single-block $\pi_u^{B_1}$ to total projection $\pi_u^B$.

Proof: Lemma F ([[S37300]]) on $[N_q]\setminus I'$ ($I'\subseteq B$ an information set of $\pi_B(V_u)$) makes $u$ full-dimensional while preserving $Y_{I'_1}\cup\cdots\cup Y_{I'_J}$; Lemma Q ([[S36820]]) on every codimension-2 face $\{x_a=x_b=1\}$ ($a\ne b\in I'_r$) kills $f$ on $\bigcup_r Y_{I'_r}$; [[S40400]] extends $f\equiv0$ to $\mathbb F_2^{N_q}$ under either (1) or (2), contradicting zero-sum freeness. Pure-algebraic $N=T$ corollary (no Lemma Q): $\mathrm{cd}^{\pm}(T)\ge\max_{u\in T}\pi_u^B-J-\lfloor\log_2K\rfloor$. NORM-BASED via [[S36820]] and [[S2303]](2).

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.2 (Theorem 1.2).

## History

- 2026-11-25 created in round 62 by line 01.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
