---
id: S0156
aliases: [S0156]
kind: conjecture
title: universal exchange law, polynomial form: e_min(t) <= C chi(t)^theta with theta < 3/10 for every integral t
status: refuted
priority: high
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041, S0100, S0106, S0112, S0150, S0152, S0155]
related: [S0056, S0057, S0157]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, open]
statement_sha: bb7bf4215908d0fb
---

## Statement

There are constants $C$ and $\theta<3/10$ such that every integral vector $t\in\mathbb Z[i]^{2^n}$, for every $n$, satisfies $e^{\min}(t)\le C\chi(t)^\theta$, where $e^{\min}(t)$ is the least $(1+i)$-adic depth over rank-attaining decompositions ([[S0100]]).

## Description

Conjecture 4.4 (polynomial form) of route 03. By [[S0152]] it is equivalent to (E$^\ast_f$) with $f=Cm^\theta$ for totally deep exchange-stable webs, and by [[S0155]] it implies the goal. It is the rank-attaining strengthening of route 01's Question 2.4 ([[S0106]]) about $\sup a_{\max}(V)$: the lattice part alone allows nothing below $\log$ and proves nothing below $M\log M$; minimality (hereditary rigidity) must supply the rest. It is far stronger than [[S0112]] (which concerns $\mathbf 1_{\Lambda_5}$ only) and is stated universally because the reduction [[S0152]] produces arbitrary integral targets $t^\ast=t-\sum c_jr_j$.

## Evidence

`attacks/round25-exchange/03-compression.md` §4, Conjecture 4.4.

Counterexample (2026-10-10): by [[S0381]] (refereed, "more precisely" clause with $t_0=t_L$) the two-strand chain spans ([[S0663]]) give integral $t$ with $\chi(t)=4L+2$ and $e^{\min}(t)=2L+2$ for every $L\ge1$ ([[S0665]]), linear in $\chi(t)$, so no law $C\chi(t)^\theta$ with $\theta<1$ holds.

## History

- 2026-10-02 created in round 25 by agent 03.
- 2026-10-10 **refuted** in round 29 route 03 (referee route 12): [[S0665]]. The reductions [[S0155]], [[S0382]] stand; the $0/1$ rank-attaining form ([[S0386]], [[S0627]]) and the layer form ([[S0112]], [[S0624]]) are untouched ([[S0670]]).
