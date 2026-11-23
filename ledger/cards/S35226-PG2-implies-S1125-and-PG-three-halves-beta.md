---
id: S35226
aliases: [S35226]
kind: theorem
title: reduction - PG_2 with exponent beta gives chi(D^n_2) >= c n^(2/beta) and N(K) <= C K^(3 beta/2); beta < 2 gives S1125 and PG below 3 (S34739)
status: deprecated
priority: high
date: 2026-11-22
round: attacks/round53-pg
uses: [S0004, S35222]
assumes: [S35347]
concludes: [S1125, S34739]
related: [S34740, S35211, S35223]
proofs: [attacks/round53-pg/01-pg-from-E-structure.md]
referees: []
superseded_by: S35349
tags: [Dicke, second-layer, third-layer, support-rank, reduction]
lean:
statement_sha: 65225ba05eee1ef8
---

## Statement

Suppose that every nonzero vector $g$ supported on the weight-2 layer (any $n$) has at most $C\chi(g)^\beta$ nonzero entries. Then $\chi(D^n_2)\ge(\binom n2/C)^{1/\beta}$ for all $n$. Moreover, for every $K$, every $K$-term combination of stabilizer states vanishing on $\{x:|x|\equiv3\ (4),\ |x|\ge7\}$ is nonzero on at most $\frac{32}3C^{3/2}4^{3\beta/2}K^{3\beta/2}$ points of weight $3$. In particular, $\beta<2$ gives [[S1125]] and the positive answer to [[S34739]] with exponent $\frac32\beta<3$.

## Description

The first part: $\delta_{n,2}$ has $\binom n2$ nonzero entries. The second part: the support form gives $N(K)\le S_3(2K)$, and then the Kruskal–Katona step of [[S35222]], $S_3(K)\le\frac{32}3S_2(2K)^{3/2}$. With $\beta=1$ one gets $N(K)=O(K^{3/2})$, the quadratic third layer through [[S34740]], but not [[S35211]], which needs $\beta<\frac32$ strictly. For the Dicke states alone nothing is gained, because $\langle1|_n\delta_{n,3}=\delta_{n-1,2}$ already transfers superlinear or quadratic bounds from layer 2 to layer 3. What is gained is the support form for all cancelling groups.

## Evidence

`attacks/round53-pg/01-pg-from-E-structure.md`, Section 1.6, Proposition 1.7.

## History

- 2026-11-22 created in round 53 by line 01.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S35349 (referee).
