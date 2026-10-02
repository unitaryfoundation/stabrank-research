---
id: S0148
aliases: [S0148]
kind: proposition
title: a deep web with a single extra F2-dependence has a cyclic lattice quotient with the deepest level the unique even cover
status: proved
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0053, S0100, S0103, S0241, S0142]
related: [S0055, S0159]
proofs: [attacks/round25-exchange/03-compression.md]
referees: []
superseded_by:
tags: [exact, 2-adic, F2-dependence]
statement_sha: abf921e783d53b71
---

## Statement

Let $W$ be a deep web with evaluation matrix $E_W$, basis lattice $L_W$, integral lattice $L_{V_W}$ and $\rho_2(W)=\mathrm{rank}_{\mathbb F_2}\{\mathbf 1_{A_l}\}_{l\in W}=|W|-1$. Then $L_{V_W}/L_W\cong R/\varpi^a$ with $a=\min_Xv(\det E_W[X,W])\ge1$, every integral vector of $V_W$ has depth $\le a$ in the basis $W$, the deepest level of $W$ is the support of the unique $\mathbb F_2$-dependence (an even cover), and a uniformly deep $W$ (one valuation level) covers every point of $\mathbb F_2^n$ an even number of times. For the triangle $A_1=F\sqcup(F+a)$, $A_2=F\sqcup(F+b)$, $A_3=(F+a)\sqcup(F+b)$ a uniformly deep independent web has depth $\le2$ and its sum is a single stabilizer state (compressible by [[S0142]](b)); cancellation to order $3$ forces a linear dependence.

## Description

Prop 2.10 and Example 2.11 of route 03. The elementary divisors of $E_W$ are those of $L_{V_W}/L_W$ and the number of trivial ones is the $\mathbb F_2$-rank ([[S0103]]); one nontrivial divisor means a cyclic quotient. The deep chain has exactly one dependence and $a=e=2L$, so a single dependence allows unbounded depth without minimality ([[S0055]]); with minimality the small cases (pairs, triangles) compress. Question [[S0159]] asks whether this always holds for uniformly deep single-dependence webs.

## Evidence

`attacks/round25-exchange/03-compression.md` §2.3.

## History

- 2026-10-02 coordinator: dependency S0107 replaced by its corrected successor S0241 (S0107 deprecated by referee 08; parts (1)–(4) unchanged).

- 2026-10-02 created and proved in round 25 by agent 03.
