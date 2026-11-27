---
id: S2262
aliases: [S2262]
kind: theorem
title: "truncated isotropic-coset closure V_mu^icell(W), exponent-0 isotropic-atom closure V_mu^iatom(W), and 4^mu functorial half-sum closure"
status: refereed
priority: archived
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S0423, S0424, S0710, S0741, S0820, S0821, S1902, S2100, S2101, S2162, S2163, S2260, S4192, S4242]
assumes: []
concludes: []
related: [S0822, S1722, S1723, S1908, S1922, S2108, S2261, S2263, S4240]
proofs: [attacks/round30-structure/30-referee22-acell-pipeline.md]
referees: [attacks/round31-argon/15-referee-round30-waves22-31.md]
superseded_by: 
tags: [lattice, cells, isotropic-subspace, truncation, atoms, half-sum, round30]
lean:
statement_sha: ab2b4a8a570adb8d
---

## Statement

In the setting of [[S2260]], for each $(T,a)\in\mathcal I_{\le\mu}^{\mathrm{acell}}(W)$ ($1\le|T|\le\mu$, $a\in\Lambda_T(A_T)$), let $U_{T,a}\le\mathrm{dir}(A_{T,a})$ be a maximal common isotropic subspace for the polar bilinear forms $\{B_{q_l}\}_{l\in T}$ on $A_{T,a}$, of codimension $c_{T,a}=\dim A_{T,a}-\dim U_{T,a}\le c_{\max}$. Partition each $A_{T,a}=\bigsqcup_{F\in A_{T,a}/U_{T,a}}F$ into the $2^{c_{T,a}}$ affine cosets of $U_{T,a}$, and on each coset $F$ let $\Phi_F=(q_l|_F)_{l\in T}:F\to\mathbb F_2^T$ be the restricted phase map (which is affine on $F$, with affine-subspace image $\Phi_F(F)$ of size $2^{r_q(F)}\le 2^{|T|}$ and affine subflat fibres $F_p=\Phi_F^{-1}(p)$). Then:
1. **(Truncated Isotropic-Coset Closure $V_\mu^{\mathrm{icell}}(W)$ — Universal Flat-Cell Log Ceiling):** Defining $B_\mu^{\mathrm{icell}}(W)=\{(-1)^{q_l}\mathbf 1_F:(T,a)\in\mathcal I_{\le\mu}^{\mathrm{acell}}(W),\ l\in T,\ F\in A_{T,a}/U_{T,a}\}$ and $V_\mu^{\mathrm{icell}}(W)=\mathrm{span}(B\setminus W)+\mathrm{span}(B_\mu^{\mathrm{icell}}(W))+\mathrm{span}(\Delta(H_\mu(W)))$ gives
   $$\dim V_\mu^{\mathrm{icell}}(W)\ \le\ (M-|W|)+|H_\mu(W)|+\sum_{(T,a)\in\mathcal I_{\le\mu}^{\mathrm{acell}}(W)}|T|\,2^{c_{T,a}}\ \le\ (M-|W|)+|H_\mu(W)|+2^{c_{\max}}\sum_{j=1}^\mu j2^j\binom{|W|}j,$$
   and replaces the flat-cell term $\max_{(T,a)\ \text{flat}}a_{\max}(V_{T,a}^{\mathbb R})$ in [[S2260]] by $\le 2\lceil\log_2\mu\rceil$ for **all $\mu\ge 1$**. In particular, at $\mu=8$ (when $A_{T,a}\cap H_8(W)=\emptyset$ for $|T|=8$), the relative exponent on $V_8^{\mathrm{icell}}(W)$ is at most $\max(s_{\mathbb R}(7),6)=8$ unconditionally ([[S2162]](1)), and is at most $6=2\lceil\log_2 8\rceil$ whenever every realised $|T|=7$ non-flat cell contains an unpunctured or single-point-punctured separating $3$-flat ([[S2165]](3)).
2. **(Truncated Isotropic-Atom Closure $V_\mu^{\mathrm{iatom}}(W)$ — Exact Exponent $0$ without Dickson Ladders):** Defining $B_\mu^{\mathrm{iatom}}(W)=\{\mathbf 1_{F_p}:(T,a)\in\mathcal I_{\le\mu}^{\mathrm{acell}}(W),\ F\in A_{T,a}/U_{T,a},\ p\in\Phi_F(F)\}$ and $V_\mu^{\mathrm{iatom}}(W)=\mathrm{span}(B\setminus W)+\mathrm{span}(B_\mu^{\mathrm{iatom}}(W))+\mathrm{span}(\Delta(H_\mu(W)))$ gives (with zero compatibility required between the choices of $U_{T,a}$ for different $(T,a)$):
   $$t\ \in\ L_{B\setminus W}+L_{B_\mu^{\mathrm{iatom}}(W)}+L_{\Delta(H_\mu(W))}\ \subseteq\ L_S\big(V_\mu^{\mathrm{iatom}}(W)\big),$$
   $$\chi_R(t)\ \le\ \dim V_\mu^{\mathrm{iatom}}(W)\ \le\ (M-|W|)+|H_\mu(W)|+\sum_{(T,a)}\sum_{F\in A_{T,a}/U_{T,a}}2^{r_q(F)}\ \le\ (M-|W|)+|H_\mu(W)|+2^{c_{\max}}\sum_{j=1}^\mu 4^j\binom{|W|}j.$$
3. **(Truncated Functorial Half-Sum Closure $V_\mu^{\mathrm{hsum}}(W)$ — Exponent $2\mu$ at $n$-Free Cost $4^\mu$):** For arbitrary quadratic phases (no bound on $c_{T,a}$), defining $B_\mu^{\mathrm{hsum}}(W)=\{(-1)^{\sum_{l\in S}q_l}\mathbf 1_{A_{T,a}}:(T,a)\in\mathcal I_{\le\mu}^{\mathrm{acell}}(W),\ S\subseteq T\}$ gives
   $$\chi_R(\varpi^{2\mu}t)\ \le\ (M-|W|)+|H_\mu(W)|+\sum_{T\in\mathcal I_{\le\mu}(W)}2^{r_\lambda(T)+|T|}\ \le\ (M-|W|)+|H_\mu(W)|+\sum_{j=1}^\mu 4^j\binom{|W|}j\ \le\ M+|H_\mu(W)|+(4|W|+1)^\mu,$$
   sharpening [[S1902]]'s $5^\mu N$ bound to $4^\mu N_{\le\mu}(W)$ and extending it to truncated deep webs.

## Description

Combines [[S2164]](2) with [[S2102]]/[[S2260]] and introduces functorial Boolean Moebius inversion on phase-atom triples $(T,b|_T,q|_T)$. In (1), partitioning each flat phase-cell $A_{T,a}$ into cosets $F=x_0+U_{T,a}$ makes all $q_l|_F$ affine on $F$, so [[S0424]] bounds every coset space $V_F$ by $2\lceil\log_2\mu\rceil$ for all $\mu\ge 1$. In (2), for each $(T,a,p)$ the sum $\sum_{F\in A_{T,a}/U_{T,a}}\mathbf 1_{F_p}$ equals the canonical phase-atom indicator $\mathbf 1_{A_{T,a,p}}$ with coefficient $1\in R$ *before* the Moebius sum over $T$ is taken, so no compatibility between different $U_{T,a}$ is needed; since $x\in A_{T,a,p}\iff T\subseteq T_W(x),\ a=b|_T,\ p=q|_T$, truncated Moebius inversion on triples $(T,a,p)$ represents $t_W$ off $H_\mu(W)$ at exact exponent $0$, replacing the $(4\lfloor n/2\rfloor+5)^\mu$ Dickson-ladder factor of [[S1722]]/[[S1922]] by the $n$-free factor $2^{c_{\max}}4^\mu$ whenever $c_{\max}$ is bounded. In (3), expanding $\mathbf 1_{A_{T,a,p}}=2^{-|T|}\sum_{S\subseteq T}(-1)^{p\cdot\mathbf 1_S}(-1)^{\sum_{l\in S}q_l}\mathbf 1_{A_{T,a}}$ directly inside the triple Moebius sum evaluates $(a,S)$ only at the same set $T$ ($2^{r_\lambda(T)}2^{|T|}\le 4^{|T|}$ states per $T$), eliminating the inner sum $\sum_{T\subseteq T'}4^{|T|}=5^{|T'|}-1$ of [[S1902]].

## Evidence

Proved in `attacks/round30-structure/30-referee22-acell-pipeline.md` Section 4 (Theorem 4.1).

## History

- 2026-10-14 created in round 30 by agent 4 (route 30).
- 2026-10-30 Needs the single-point puncture at $k=3$, $|T|=7$, kept in S4192(3). attacks/round36-referee/Y3-report.md.
- 2026-10-31 Route 30 section 4 invokes S2260, not S2102; the isotropic clause of S2164 stands in S4242(2); attacks/round36-referee/Y8-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
