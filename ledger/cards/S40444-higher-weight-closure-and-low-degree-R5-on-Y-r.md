---
id: S40444
aliases: [S40444]
kind: theorem
title: higher-weight closure and low-degree R5 move on Y_B^(r) (NORM-BASED) - frame change, Theorem AC with H_n^(r) = floor(Lambda(K) + log2 n) + 2r - 3, and Prim clusters of residual dimension >= d_u / 4
status: deprecated
priority: normal
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0373, S35820, S36660, S36780, S36820, S37300, S37381]
assumes: []
concludes: []
related: [S37382, S37383, S37384, S35500, S40443, S40445, S40450]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: []
superseded_by: S40521
tags: [Dicke, closure, frame-change, Lagrangian-distance, cluster, general-k, NORM-BASED]
lean:
statement_sha: b9af18c9d6f1c1ab
---

## Statement

Let $r\ge2$ be an integer, $B\subseteq[N_q]$ a coordinate set, and $Y_B^{(r)}=\{x\in\mathbb F_2^{N_q}:|x_B|\ge r\}$. Let $\phi:\mathbb F_2^{N_q}\to\mathbb C$ vanish on $Y_B^{(r)}$, $(T,c)$ a zero-sum free decomposition of $\phi$ with $K=|T|$ terms and nonzero coefficients, $\pi_w=\dim\pi_B(V_w)$, and $H_n^{(r)}=\lfloor\Lambda(K)+\log_2n\rfloor+2r-3$ ($\Lambda$ of [[S36660]]).
(a) For any $u\in T$ and information set $B'\subseteq B$ of $\pi_B(V_u)$, the Clifford $g$ of [[S37300]](a) makes $gu$ full-dimensional, preserves $\delta$, $\dim\pi_{B'}(V_w)$, $\mathrm{cd}_u$, nonzero coefficients and zero-sum freeness, and maps $\phi$ to $g\phi$ vanishing on $Y_{B'}^{(r)}$.
(b) Let $u\in T$, $\rho\ge0$, $N=B(u,\rho)$, $n=|N|$. If $\mathrm{cd}_u(N)\le\pi_u-r$, then some $v\in T$ satisfies $\rho<\delta(u,v)\le\rho+H_n^{(r)}$.
(c) Let $u\in T$ and $s\ge1$ with $\pi_u\ge P_s^{(r)}+\Gamma_s^{(r)}=sH_s^{(r)}(2+2h_s)+s+r-1$, where $P_s^{(r)}=sH_s^{(r)}h_s+s+r-1$ and $\Gamma_s^{(r)}=sH_s^{(r)}(2+h_s)$. Then there exists $S_s\subseteq T$ containing $u$ with $|S_s|=s+1$ and $\mathrm{MST}_\delta(S_s)\le\Gamma_s^{(r)}$; consequently $U=\pi_B(X(G_{S_s}(u)))\le\mathbb F_2^B$ satisfies $\dim U\ge\pi_u-\Gamma_s^{(r)}-s\ge P_s^{(r)}-s\ge r$, and some $Q\in G_{S_s}(u)$ fixes $S_s$ and has $|X(Q)\cap B|\ge r$.
(d) For any nonzero $g\in\mathbb C^{2^n}$ supported on $\Lambda_k$ ($k\ge1$, $B=[n]$, $r=k+1$) with support hypergraph $H$, optimal decomposition $T$, and $S_s$ as in (c) ($D_U=\dim X(G_{S_s}(u))\ge k+1$), let $I\subseteq[n]$ be an information set of $X(G_{S_s}(u))$ and $S\subseteq I$ its $k+1$ vertices of smallest degree in $H$. Then some $Q\in G_{S_s}(u)$ has $S\subseteq\mathrm{supp}(X(Q))$, giving $\chi(g)\ge(s+1)+\chi(g|_{x_S=0})$ and $|H|-|H-S|\le\frac{k(k+1)}{D_U}|H|$. Moreover, taking $s\ge1$ maximal subject to $P_s^{(k+1)}+\Gamma_s^{(k+1)}\le d_u$ guarantees $D_U\ge\frac14 d_u$.

## Description

Direct generalization of the Round-56 engine ([[S37300]], [[S37382]], [[S37383]], [[S37384]]) from weight-$\ge2$ vanishing ($Y_B$) to weight-$\ge r$ vanishing ($Y_B^{(r)}$), enabling direct descent on $D^n_k$ and arbitrary weight-$k$ hypergraphs without passing through $W$-products. Each face $W_R=\{x_i=1\ \forall i\in R\}$ ($|R|=r$) has codimension $r$, shifting $H_n$ additively by $2(r-2)$ only; and every subspace $U\le\mathbb F_2^B$ of dimension $\ge r$ has an information set of size $r$, so every coset meets $Y_B^{(r)}$. At the end of Prim, $U=X(G_{S_s}(u))$ retains dimension $\ge\frac14 d_u$, allowing one to choose the $k+1$ deleted vertices inside an information set $I$ of $U$ with minimum degree in $H$. On $D^n_k$ directly with [[S35500]](c) this yields $\chi(D^n_k)\ge n^{(4k-2)/(3k-1)-o(1)}$ ($\frac65$ at $k=2$, $\frac54$ at $k=3$, $\to\frac43$). NORM-BASED through [[S36820]] / [[S2303]].

## Evidence

`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, Section 1.4 (Theorem 1.5).

## History

- 2026-11-25 created in round 62 by line 02.
