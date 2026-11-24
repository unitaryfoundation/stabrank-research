---
id: S39900
aliases: [S39900]
kind: definition
title: gain G(m) = fs(W_m)/Q(m-1), lossy gain G_d(m) = fs(W_m)/Q(m-d), ball rank beta(n) = fs of the radius-1 Hamming ball on n bits, ball ratio rho(n) = beta(n)/Q(n-1)
status: stated
priority: normal
date: 2026-11-23
round: attacks/round61-gain
uses: [S0001, S0004, S4483]
assumes: []
concludes: []
related: [S39600, S39601, S39526, S39522, S4485, S4522]
proofs: []
referees: []
superseded_by:
tags: [full-support, W-state, gain, ball, definition, round61]
lean:
statement_sha: 40e4685fd17d6e8e
---

## Statement

Let $\mathrm{fs}(f)$ be the least number of $\mathbb Z_4$-quadratic phases $x\mapsto\kappa\,i^{a(x)}$, $a(x)=\sum_il_ix_i+2\sum_{i<j}b_{ij}x_ix_j$, whose span contains $f$, and $Q(n)=\mathrm{fs}(\delta_0)$ on $\mathbb F_2^n$, $Q(0)=1$ (S4483). For $m\ge1$ and $1\le d\le m$ put $G_d(m)=\mathrm{fs}(W_m)/Q(m-d)$ and $G(m)=G_1(m)$, the gain. For $n\ge0$ let $B_n=\mathbf 1[|y|\le1]$ on $\mathbb F_2^n$ (the radius-1 Hamming ball, $B_0=1$), $\beta(n)=\mathrm{fs}(B_n)$, and for $n\ge1$ the ball ratio $\rho(n)=\beta(n)/Q(n-1)$.

## Description

The gain $G$ is the quantity of S39601 and of round 61. $G_d(m)$ is nondecreasing in $d$ because $Q$ is nondecreasing. The lossy forms $G_d$ with $d\le(1-c)m$ are the ones allowed by the round 61 brief (S39903).

$W_m$ restricted to the odd coset $O$, in the coordinates $y=(x_1,\dots,x_{m-1})$, is $B_{m-1}$. So $\beta(m-1)$ is the $F_1(m)$ of S39522, and $\rho(m-1)$ is line 04's creation ratio $\rho_1(m)$ (S39526 at $J=1$). Relations: S39906.

## Evidence

`attacks/round61-gain/01-formulation-small-cases.md` §1.1.

## History

- 2026-11-23 created in round 61 by line 01.
- 2026-11-24 adopted into the ledger from round 61 (`attacks/round61-gain/`).
