---
id: S0160
aliases: [S0160]
kind: definition
title: extra F2-dependence, odd cover, unit lift, height, socle filtration of the off-U system
status: stated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0053]
related: [S0100, S0103]
proofs: []
referees: []
superseded_by:
tags: [definition, exact, 2-adic, F2-dependence]
statement_sha: ae0b9dfe5976cb6c
---

## Statement

Let $E\in R^{X\times H}$ be the off-$U$ evaluation matrix of the high pieces of a decomposition of $\mathbf 1_{\Lambda_k}$ at threshold $T$ ($R=\mathbb Z[i]_{(\varpi)}$, $X=\mathbb F_2^n\setminus U$, entries $\tau_h(x)\mathbf 1_{A_h}(x)$), $\Gamma_0=ER^H$ its column lattice, $L_X$ the saturation of $\Gamma_0$ in $R^X$, and $\Gamma_j=\{y\in L_X:\varpi^jy\in\Gamma_0\}$ (socle filtration). An $\mathbb F_2$-dependence is $D\subseteq H$ with $\sum_{h\in D}\mathbf 1_{A_h\setminus U}=0$ over $\mathbb F_2$, equivalently with odd cover $O_D=\{x:\#\{h\in D:x\in A_h\}\ \text{odd}\}\subseteq U$. A unit lift of $D$ is $u_D=\sum_{h\in D}g_hs_h$ with $g_h\in R^\times$. $D$ is extra if $\mathbf 1_D$ is not the reduction mod $\varpi$ of a vector of the saturated kernel $\ker E\cap R^H$. The height of $D$ is $h(D)=\max\{a:\text{some unit lift has }u_D|_X\in\varpi^aL_X\}$.

## Description

Vocabulary for Cor 10.6(1) of route 10 ([[S0053]]): a cheap decomposition has $\mathbb F_2$-dependences among its restricted high indicators beyond the reductions of $\mathbb Q(i)$-dependences. The socle filtration $\Gamma_0\subseteq\Gamma_1\subseteq\dots\subseteq L_X$ has $L_X/\Gamma_0\cong\bigoplus R/\varpi^{a_i}$ (Smith form, Prop 10.5); a cyclic summand with $a_i>0$ is a tower. Route 01's lattice $L_S(V)$ ([[S0100]]) is the analogous object on the whole cube for all stabilizer states of the span.

## Evidence

`attacks/round25-exchange/04-F2-dependence.md` §1.

## History

- 2026-10-02 created in round 25 by agent 04.
