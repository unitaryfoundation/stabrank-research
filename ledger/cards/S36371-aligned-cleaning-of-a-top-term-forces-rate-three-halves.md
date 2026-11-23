---
id: S36371
aliases: [S36371]
kind: theorem
title: aligned cleaning of a top term - if no block-directed Pauli fixes a maximal term and two of its cleaners, all cleaners but one are weakly aligned, they cover the faces, and pieces of deficiency at most delta_0 number at least 2^((p-1)/3 - delta_0 - 3)
status: refereed
priority: high
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S34250, S36091, S36240]
assumes: []
concludes: []
related: [S36092, S36173, S35970, S36090, S36093, S36372, S36373, S4440]
proofs: [attacks/round54-second-layer/18-rate-one-adversary.md]
referees: [attacks/round54-second-layer/20-referee-18.md]
superseded_by:
tags: [W-state, product, alignment, multi-face, move, rate, second-layer]
lean:
statement_sha: eb75948def3ba400
---

## Statement

Let $T$ be a finite set of pairwise non-proportional stabilizer states with nonzero coefficients $c_u$, $B$ a set of coordinates, and suppose $\sum_{u\in T}c_uu$ vanishes at every point with at least two ones in $B$. Let $t\in T$, $d=\dim A_t$, $p=\dim\pi_B(A_t)\ge7$, $I_B\subseteq B$ a set of $p$ coordinates independent on $A_t$, $Y=A_t\cap\{x:|x_{I_B}|\ge2\}$, $s=\lceil(p-1)/3\rceil$, and $R=\{u\in T\setminus\{t\}:A_u\cap Y\ne\emptyset\}$; assume $\dim A_u\le d$ for all $u\in R$. For $u\in R$ put $F_u=A_t\cap A_u$, $\psi_u=u/t$ on $F_u$, $\iota_u=\dim\{v:\psi_u(x+v)=\psi_u(x)\ \forall x\in F_u\}$, $\mathrm{cd}_u=d-\dim F_u$ and $\delta_u=\dim F_u-\iota_u$. If no Hermitian Pauli operator whose $X$-part has at least two ones in $B$ fixes $t$ and two elements of $R$, then: (i) at most one $u_1\in R$ has $\iota_{u_1}>d-s$; (ii) $\sum_{u\in R\setminus\{u_1\}}2^{-\mathrm{cd}_u}\ge\frac18$; (iii) for every integer $\delta_0\ge0$, $2^{\delta_0-s}\#\{u\in R\setminus\{u_1\}:\delta_u\le\delta_0\}\ge\frac18-\sum_{u\in R\setminus\{u_1\},\,\delta_u>\delta_0}2^{-\mathrm{cd}_u}$; in particular, if $\delta_u\le\delta_0$ for all $u\in R$ then $|R|\ge1+2^{s-\delta_0-3}$.

## Description

What rate-tightness forces at a top term. (i): for two cleaners, [[S36091]] at $k=2$ gives Hermitian Paulis fixing $t,u,u'$ on a space of $X$-parts of dimension $\ge d-\sigma_u-\sigma_{u'}-\min(e_u,e_{u'})$ ($\sigma=d-\iota$), and $e_u\le\sigma_u$ by maximality; projecting to $\mathbb F_2^{I_B}$ and using that a $2$-dimensional subspace has a weight-$2$ vector, $\sigma_u+\sigma_{u'}+\min\ge p-1$. (ii): the face identity forces every point of $Y$ outside the zero set of $c_t+c_{u_1}\psi_{u_1}$ into another cleaner; a non-constant stabilizer phase has level sets of density $\le\frac34$ (Reed-Muller distance), and $|Y|\ge\frac{15}{16}2^d$. (iii): a cleaner with $\delta_u\le\delta_0$, $u\ne u_1$, has $\dim F_u\le d-s+\delta_0$. Failure of the hypothesis is a group move of rate $\frac32$ ([[S36172]]). This contains [[S36092]](b) (cut partners have $\sigma\le4<s$ for $p\ge14$, and S36092(a) forces two of them) and removes its one-partner-per-face model: faces may be killed by any combination, and only aligned pieces are excluded. Maximality is needed: the lifted triple [[S35970]] is rate-tight with two aligned cleaners larger than $t$. What is left is cleaning by pieces of large deficiency on large overlaps (sieve partners), see [[S36372]], [[S36373]].

## Evidence

`attacks/round54-second-layer/18-rate-one-adversary.md`, Section 1.2 (Theorem 2, relation to S36092, the lifted triple).

## History

- 2026-11-22 created in round 54 (wave 3) by line 18.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); refereed by attacks/round54-second-layer/20-referee-18.md (fixes listed there).
