---
id: S36330
aliases: [S36330]
kind: theorem
title: cluster move - a rank-r group inside Stab(t) plus a random character kills each term within Lagrangian distance delta of t with probability at least 1 - 2^(delta - r)
status: refereed
priority: high
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S36240, S35820]
assumes: []
concludes: []
related: [S36172, S36173, S36092, S36091, S35821, S35970, S35860, S36331, S36332, S36333]
proofs: [attacks/round54-second-layer/17-rate-above-one.md]
referees: [attacks/round54-second-layer/19-referee-17.md]
superseded_by:
tags: [W-state, product, Pauli-projection, group-move, Lagrangian, rate, second-layer]
lean:
statement_sha: 517fac0f97c56746
---

## Statement

For a stabilizer state $u$ on $n$ qubits let $L_u\subseteq\mathbb F_2^{2n}$ be its stabilizer group modulo phases and $\delta(t,u)=n-\dim(L_t\cap L_u)$. Let $\gamma(a,b)=\chi(W_a\otimes W_b)$ with blocks $B_1,B_2$, let $T$ be a finite set of stabilizer states with $W_a\otimes W_b\in\mathrm{span}\,T$, $t\in T$, $r\ge1$, and $P\subseteq B_1$ with $|P|=r+1$ and $\pi_P(V_t)=\mathbb F_2^P$, $V_t$ the direction space of the support of $t$. Put $\kappa_r(t)=\sum_{u\in T}\big(1-2^{-\max(0,r-\delta(t,u))}\big)$. Then
$$|T|\ \ge\ \lceil\kappa_r(t)\rceil+\gamma(a-r-1,b).$$
Moreover, if $U\subseteq T$ satisfies $\sum_{u\in U}2^{-\max(0,r-\delta(t,u))}<1$, then $|T|\ge|U|+\gamma(a-r-1,b)$. The same holds at layer 1 with $\chi(W_{m-r-1})$ in place of $\gamma(a-r-1,b)$, for $T$ spanning $W_m$ and $r+1\le\dim V_t$.

## Description

A group move of rate above one that needs no Pauli fixing three terms. Lift a basis of the even-weight code $E_P$ to $Q_1,\dots,Q_r\in\mathrm{Stab}(t)$; $H=\langle Q_i\rangle$ is abelian, avoids $-I$ and maps isomorphically onto $E_P$, so it satisfies [[S36240]]. Inside $L_t$, $\dim(\bar H\cap L_u)\ge r-\delta(t,u)$, so $u$ is an eigenvector of a subgroup $H_u$ of rank $\ge r-\delta(t,u)$; $u$ dies iff $\chi|_{H_u}$ differs from the eigenvalue character, which for uniform $\chi$ fails with probability $2^{-\mathrm{rank}H_u}$. Expectation and the union bound give the two claims. Lagrangian distance: $\delta(t,u)=d_t+e_u-\dim\mathrm{rad}(u/t)$ when the supports meet, so $\sigma_u+e_u-1\le\delta\le\sigma_u+e_u$ in the notation of [[S36091]]; for normalized states $|\langle t|u\rangle|\in\{0,2^{-\delta/2}\}$.

Rate: a cluster of $k$ terms within distance $D_0$ of $t$ is killed on $D_0+\lceil\log_2k\rceil+2$ coordinates. Respects the local barrier [[S36173]](b): in the lifted triple [[S35970]] $\delta(t,u_i)=D+1$ exceeds every admissible $r$. With rank-one hits only, signs forbid odd relations among $+1$ partners (route file 1.2 (ii)); the random character avoids this. The layer-1 giant web (S35860) is a unit-step Lagrangian path (staircase flats), so it is caught with rate about $2$ at layer 1.

## Evidence

`attacks/round54-second-layer/17-rate-above-one.md`, Sections 1.1 (Lemma A), 1.2 (Theorem B), 1.5 (tests T1-T3).

## History

- 2026-11-22 created in round 54 by line 17.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/19-referee-17.md (fixes listed there).
