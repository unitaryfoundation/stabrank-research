---
id: S35357
aliases: [S35357]
kind: proposition
title: upward transfer, cover form - the top support of a vector on weights <= k+1 has matching number <= (k+2) chi, so |top| <= (k+1)(k+2) chi T_k(chi); both factors sharp
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0031, S35340, S33171]
assumes: []
concludes: []
related: [S35342, S35355, S35358]
proofs: [attacks/round53-pg/04-layer-ladder.md]
referees: []
superseded_by: S35410
tags: [Dicke, support-rank, ladder, transfer, projection-separation]
lean:
statement_sha: aa7929e8712be2ba
---

## Statement

Let $k\ge0$ and let $g\ne0$ be supported in $\{x:|x|\le k+1\}$, $K=\chi(g)$, and $H$ the set of weight-$(k+1)$ points of $\mathrm{supp}\,g$, viewed as a $(k+1)$-uniform hypergraph on the coordinates. Then the matching number of $H$ is at most $(k+2)K$, its vertex-cover number is at most $(k+1)(k+2)K$, and $|H|\le(k+1)(k+2)K\cdot T_k(K)$. The first two bounds are sharp up to the factor $k+2$: the matching vector $\sum_{b=1}^m|1^{k+1}\rangle_{B_b}$ on disjoint blocks has $\chi=\lceil m/2\rceil$ and matching and cover number $m$.

## Description

The projection-separation recursion ([[S0031]], as in [[S35342]]) with potential the number of edges of a fixed matching still in the top support: a killed term costs at most $k+2$ coordinates, each in at most one matching edge. A maximal matching's vertices cover $H$, and a coordinate lies in at most $T_k(K)$ top points (slice $\langle1|_j$). The matching vector is Clifford-equivalent (CNOTs inside each block, $1^{k+1}\mapsto10^k$) to $W_m\otimes|0\rangle$, so its rank is $\lceil m/2\rceil$ ([[S35346]]); stars $W_{2K}\otimes|1^k\rangle$ attain the degree factor at $k=1$. A gain in the exponent therefore needs a trade-off (large cover forces small degrees), which is a restatement of $\beta_{k+1}<\beta_k+1$ unless paid for by decomposition structure ([[S35355]], [[S35354]]).

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.6 (Proposition 1.10).

## History

- 2026-11-22 created in round 53 by line 04.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S35410 (referee).
