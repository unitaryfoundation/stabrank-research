---
id: S35825
aliases: [S35825]
kind: theorem
title: reduction, BM (S35824) implies chi(D^n_2)/n -> infinity, and BM with C_r polynomial in r implies the second-layer milestone chi(D^n_2) >= n^(1+eps)
status: deprecated
priority: high
date: 2026-11-22
round: attacks/round54-second-layer
uses: [S0001, S0004, S0030, S35821]
assumes: [S35824]
concludes: [S1125]
related: [S35823, S35822]
proofs: [attacks/round54-second-layer/02-exact-cancellation.md]
referees: []
superseded_by: S36095
tags: [Dicke, second-layer, reduction, W-state, product]
lean:
statement_sha: c51717a5a5327e73
---

## Statement

Assume [[S35824]] with constants $\delta$, $C_r$. Then for every $r\ge0$ there is $E_r(m)=O_r(m^{1-\delta})$ with $\chi(W_a\otimes W_b)\ge\frac12\max(a,b)+\frac{r+2}2\min(a,b)-E_r(m)$ for all $1\le a,b\le m$; hence $\chi(D^n_2)/n\to\infty$. If moreover $C_r\le C(r+1)^A$ for constants $C,A$, then for every $\epsilon<\delta/(A+3)$, $\chi(D^n_2)\ge n^{1+\epsilon}$ for all large $n$, which is [[S1125]].

## Description

Same induction as [[S35823]] with the potential $\frac12\max+\frac{r+2}2\min$. A decomposition below the potential has, by block reach (S35500 at $k=2$), a term of dimension above $C_rK^{1-\delta}+2$; its face of codimension $2$ (two coordinates of one block, where $W_a\otimes W_b$ vanishes) violates the conclusion of BM, so some Pauli $Q$ of $X$-weight $\ge3$ stabilizes $r+2$ terms, and the move [[S35821]] removes all of them with two coordinates of one block. The potential drops by at most $r+2$ per move; the base is the W law ([[S0030]]). For the second part take $r\approx m^{\delta/(A+3)}$. Then $\chi(D^n_2)\ge\chi(W_{\lfloor n/2\rfloor}\otimes W_{\lceil n/2\rceil})$.

## Evidence

`attacks/round54-second-layer/02-exact-cancellation.md`, Section 1.9 (Reduction S35825).

## History

- 2026-11-22 created in round 54 by line 02.
- 2026-11-23 adopted into the ledger from round 54 (`attacks/round54-second-layer/`); deprecated in favour of S36095 (referee).
