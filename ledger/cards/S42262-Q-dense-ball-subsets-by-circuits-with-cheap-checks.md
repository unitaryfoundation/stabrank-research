---
id: S42262
aliases: [S42262]
kind: question
title: Q CHECK - is a layer-dense subset of the ball B(K,t_K) accepted by a nondeterministic XOR-AND circuit with aK products and bK two-way checks, 0.056a+0.028b below 0.02298134-eps?
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S42086-and-count-ball
uses: [S42086]
related: [S42084, S42087, S42088, S42263, S42264]
proofs: []
referees: []
tags: [T-count, question]
statement_sha: 27e080ff6d7b7dd3
---

## Statement

In a nondeterministic XOR-AND circuit as in [[S42086]], call a product gate $z_k=a_kb_k$ a check if its output $z_k$ enters exactly one acceptance condition, $z_k=0$, and no wire and no other condition. With $t_K$ as in [[S42163]]: are there $a,b\ge0$ and $\varepsilon\ge0$ with $0.02298134-\varepsilon>0.056a+0.028b$ such that, for every sufficiently large even $K$ and every $w\le t_K$, some set $S\subseteq\{x:|x|\le t_K\}$ with $|S\cap\{x:|x|=w\}|\ge2^{-\varepsilon K-o(K)}\binom Kw$ is accepted by such a circuit with at most $aK+o(K)$ product gates that are not checks and at most $bK+o(K)$ checks?

## Description

A yes gives [[S42084]] with $\tau=4a+2b$ ([[S42263]]), hence the goal [[S41810]] through [[S42085]]. A yes to [[S42086]] is a yes here with $b=0$, so this question is weaker and still sufficient. A check imposes $a_kb_k=0$, a 2-clause on affine literals; checks are priced at two $T$ by the weighted gadget of [[S42261]] instead of four.

The counting bound [[S42264]] gives $1.58496a+b\ge0.51926-\varepsilon$, so the cost is at least $0.014539-0.028\varepsilon$; for check-only circuits at $\varepsilon=0$ the open window is $0.51926\le b<0.82076$ (for [[S42086]], products only: $0.32761\le a<0.41038$).

## History

- 2026-12-02 Stated by agent D (pull request 44).
