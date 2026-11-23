---
id: S35225
aliases: [S35225]
kind: question
title: PG_2 - is every vector supported on the weight-2 layer with stabilizer rank K nonzero on at most C K^beta points, for some beta < 2?
status: deprecated
priority: high
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001]
assumes: []
concludes: []
related: [S35222, S35226, S35227, S35228, S1125, S0338, S34739]
proofs: []
referees: []
superseded_by: S35347
tags: [Dicke, second-layer, support-rank, open]
lean:
statement_sha: e34322c916f41055
---

## Statement

Are there $\beta<2$ and $C$ such that for every $n$ and every nonzero $g\in(\mathbb C^2)^{\otimes n}$ supported on $\{x\in\mathbb F_2^n:|x|=2\}$, the number of $x$ with $g(x)\ne0$ is at most $C\,\chi(g)^\beta$?

## Description

This is the layer-2 polynomial group lemma in support form. By the sieve $\frac12(f-S^{\otimes n}f)$ on even states, it is equivalent (with $C$ changed) to the following: a $K$-term combination vanishing on the weights $6,10,14,\dots$ is nonzero on at most $C'K^\beta$ weight-2 points. Known: $\beta=2$ holds with $C=8$ ([[S35222]]), and $\beta\ge1$. It gives [[S1125]] and the superlinear third-layer support form ([[S35226]]). $\beta=1$ would give [[S0338]] for all weighted graphs and $N(K)=O(K^{3/2})$. It is equivalent to the dense law [[S35227]] ([[S35228]]): only dense weighted graphs on $\Theta(K)$ vertices matter. Thin cells such as $W_3\otimes W_b$, the round-52 wall [[S32940]], satisfy $\beta=1$ automatically. Line 04 of round 53 may card the same question as PG$_k$ at $k=2$; merge if so.

## Evidence

`attacks/round53-pg/01-pg-from-E-structure.md`, Sections 1.6 and 1.7.

## History

- 2026-11-22 created in round 53 by line 01.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S35347 (referee).
