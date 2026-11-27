---
id: S40521
aliases: [S40521]
kind: theorem
title: higher-weight closure and low-degree R5 move on Y_B^(r) (NORM-BASED, corrected) - frame change, Theorem AC with H_n^(r) = floor(Lambda(K) + log2 n) + 2r - 3, and Prim clusters of residual dimension >= d_u / 4
status: proved
priority: archived
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0373, S35820, S36660, S36780, S36820, S37300, S37381]
assumes: []
concludes: []
related: [S37382, S37383, S37384, S35500, S40443, S40444, S40445, S40522, S40524]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md, attacks/round62-dicke-beyond-32-25/04-referee-02.md]
referees: []
superseded_by:
tags: [Dicke, closure, frame-change, Lagrangian-distance, cluster, general-k, NORM-BASED]
lean:
statement_sha: 5d1b041d00af56f4
---

## Statement

Let $r\ge2$ be an integer, $B\subseteq[N_q]$ a coordinate set, and $Y_B^{(r)}=\{x\in\mathbb F_2^{N_q}:|x_B|\ge r\}$. Let $\phi:\mathbb F_2^{N_q}\to\mathbb C$ vanish on $Y_B^{(r)}$, $(T,c)$ a zero-sum free decomposition of $\phi$ with $K=|T|$ terms and nonzero coefficients, $\pi_w=\dim\pi_B(V_w)$, $B(u,\rho)=\{w\in T:\delta(u,w)\le\rho\}$, $h_s=\sum_{i=1}^s\frac1i$, and $H_n^{(r)}=\lfloor\Lambda(K)+\log_2n\rfloor+2r-3$ ($\Lambda$ of [[S36660]]).
(a) For any $u\in T$ and information set $B'\subseteq B$ of $\pi_B(V_u)$, the Clifford $g$ of [[S37300]](a) makes $gu$ full-dimensional, preserves $\delta$, $\dim\pi_{B'}(V_w)$, $\mathrm{cd}_u$, nonzero coefficients and zero-sum freeness, and maps $\phi$ to $g\phi$ vanishing on $Y_{B'}^{(r)}$.
(b) Let $u\in T$, $\rho\ge0$ an integer, $N=B(u,\rho)$, $n=|N|$. If $\mathrm{cd}_u(N)\le\pi_u-r$, then some $v\in T$ satisfies $\rho<\delta(u,v)\le\rho+H_n^{(r)}$.
(c) Let $u\in T$ and $s\ge1$ an integer with $\pi_u\ge P_s^{(r)}+\Gamma_s^{(r)}=sH_s^{(r)}(2+2h_s)+s+r-1$, where $P_s^{(r)}=sH_s^{(r)}h_s+s+r-1$ and $\Gamma_s^{(r)}=sH_s^{(r)}(2+h_s)$. Then there exists $S_s\subseteq T$ containing $u$ with $|S_s|=s+1$ and $\mathrm{MST}_\delta(S_s)\le\Gamma_s^{(r)}$; consequently $U=\pi_B(X(G_{S_s}(u)))\le\mathbb F_2^B$ satisfies $\dim U\ge\pi_u-\Gamma_s^{(r)}-s\ge P_s^{(r)}-s\ge r$, and some $Q\in G_{S_s}(u)$ fixes $S_s$ and has $|X(Q)\cap B|\ge r$.
(d) For any nonzero $g\in\mathbb C^{2^n}$ supported on $\Lambda_k$ ($k\ge1$, $B=[n]$, $r=k+1$) with support hypergraph $H$, optimal decomposition $T$, and $u\in T$, $s\ge1$, $S_s$ as in (c) ($D_U=\dim X(G_{S_s}(u))\ge k+1$), let $I\subseteq[n]$ be an information set of $X(G_{S_s}(u))$ and $S\subseteq I$ its $k+1$ vertices of smallest degree in $H$. Then some $Q\in G_{S_s}(u)$ has $S\subseteq\mathrm{supp}(X(Q))$, giving $\chi(g)\ge(s+1)+\chi(g|_{x_S=0})$ and $|H|-|H-S|\le\frac{k(k+1)}{D_U}|H|$. Moreover, for every $s\ge1$ satisfying $P_s^{(k+1)}+\Gamma_s^{(k+1)}\le d_u$ (in particular maximal such $s$), one has $D_U\ge\frac14 d_u$.

## Description

Statement-hygiene tightening of [[S40444]]: defines $B(u,\rho)$ and $h_s$ inline so every symbol in the Statement is defined in the Statement or `uses` (per `ledger/TEMPLATE.md`), and notes in (d) that the residual-dimension bound $D_U\ge\frac14 d_u$ holds for every $s\ge1$ satisfying $P_s^{(k+1)}+\Gamma_s^{(k+1)}\le d_u$ (maximality is not needed). All mathematical arguments are verified in `04-referee-02.md` §2.4. NORM-BASED through [[S36820]] / [[S2303]].

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.4 (Theorem 1.5); referee verification in `attacks/round62-dicke-beyond-32-25/04-referee-02.md`, Section 2.4.

## History

- 2026-11-25 created in round 62 by referee 04, superseding [[S40444]] (inline definitions of $B(u,\rho)$ and $h_s$; clarified quantifier in (d)).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
