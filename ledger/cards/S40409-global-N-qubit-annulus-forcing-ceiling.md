---
id: S40409
aliases: [S40409]
kind: proposition
title: global N-qubit annulus-forcing ceiling - sign-free Lemma P escapes S37853(a), but single-annulus forcing with threshold F(K) >= a K^lambda caps R5 descents on N qubits at O(N^(2/(1+lambda))) (O(N^(4/3)) for Lambda)
status: deprecated
priority: high
date: 2026-11-25
round: attacks/round62-dicke-beyond-32-25
uses: [S0001, S0004, S35821, S36660, S37853, S37880, S38018, S40402, S40403, S40404]
assumes: []
concludes: []
related: [S37742, S37782, S37881, S37911, S37942, S38297, S40407]
proofs: [attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md]
referees: []
superseded_by: S40604
tags: [barrier, ceiling, descent, multi-block, W-state, tower]
lean:
statement_sha: a00ddab4d1bac843
---

## Statement

(a) Unlike [[S37381]] (whose $+|N|$ budget caps certified sets at $\pi_u-1$, [[S37853]](a)), sign-refined Lemma P ([[S37880]]) and multi-block Lemma P$^{\pm}_J$ ([[S40402]]) certify fixed sets of size at least $\frac{25}{57}|N\setminus\{u\}|$ (resp. $\frac{1319}{3367}|N\setminus\{u\}|$) with no upper bound on $|N|$ once $\mathrm{MST}_\delta(N)\le\pi_u-6$ (resp. $\le\pi_u^B-J-6$).
(b) In any descent on $W_m^{\otimes J}$ ($N=Jm$ qubits) by single-Pauli R5 moves across arbitrary active blocks (at most $s\le N/2$ stages, active qubit count $N_i\le N$, rank $K_i$), if each stage $i$ certifies $G_i<\frac{N_i}{3F(K_i)}+1$ fixed terms where $F(K)\ge aK^\lambda$ ($a>0$, $\lambda\in[0,1]$) — as when [[S40403]] acts on decompositions of bounded Lagrangian-class multiplicity — then
$$\sum_{i=0}^{s-1}G_i\ \le\ \max\left((1+\lambda)N,\ \left(\frac{(1+\lambda)N^2}{3a}\right)^{\frac{1}{1+\lambda}}\right).$$
With $F=\Lambda$ of [[S36660]] ($a=24$, $\lambda=\frac12$), this is at most $\max(\frac32N,\,(N^2/48)^{2/3})<\max(\frac32N,\,\frac{1}{13}N^{4/3})$.

## Description

Sharp total-qubit companion to [[S37742]] and [[S37853]] after removing the $+|N|$ sign-accounting ceiling. Proof of (b): with $S_i=\sum_{j\ge i}G_j\le K_i$, the mean value theorem gives $S_i^{1+\lambda}-S_{i+1}^{1+\lambda}\le(1+\lambda)S_i^\lambda G_i<\frac{(1+\lambda)N}{3a}+(1+\lambda)S_0^\lambda$; summing over $s\le N/2$ stages yields the bound.

Consequence: [[S40404]] ($\chi(W_m^{\otimes J})\ge(Jm)^{4/3-o(1)}=N^{4/3-o(1)}$) attains the exact global exponent ceiling of single-annulus forcing with black-box $\Lambda(K)=K^{1/2+o(1)}$ in total qubits $N$. Reaching the Height Lemma [[S38018]] threshold $m^{2+\epsilon}$ at $J\le m^\eta$ ($\eta<\epsilon/2$) requires $\chi>m^{2+2\eta}\ge N^2$, which cannot come from single-annulus forcing at any $\lambda\ge0$ without dense forcing ($\gg1$ terms per annulus, e.g. large Lagrangian classes or large shared-$B$-factor classes).

## Evidence

`attacks/round62-dicke-beyond-32-25/01-signfree-directional-closure.md`, Section 1.7 (Proposition 1.10).

## History

- 2026-11-25 created in round 62 by line 01.
