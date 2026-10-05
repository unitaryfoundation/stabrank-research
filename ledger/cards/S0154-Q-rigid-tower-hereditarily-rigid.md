---
id: S0154
aliases: [S0154]
kind: question
title: is the rigid tower hereditarily rigid, i.e. chi(t_1 tensor m) = 2^m and e_min(t_1 tensor m) = m?
status: claimed
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0006, S0100, S0105, S0140, S0150]
related: [S0106, S0153]
proofs: []
referees: []
superseded_by:
tags: [exact, 2-adic, exchange, open, ground-truth]
statement_sha: 058e28e670378153
---

## Statement

For the rigid tower of [[S0105]] ($V_1^{\otimes m}$ with $t_1^{\otimes m}=\varpi^{-m}\sum_\epsilon(-1)^{m-|\epsilon|}i^{\epsilon\cdot u}$): is $\chi(t_1^{\otimes m})=2^m$ for all $m$, and is $e^{\min}(t_1^{\otimes m})=m$, i.e. is the tower's decomposition exchange-stable ([[S0150]])?

## Description

Question 3.6 of route 03. The tower is the only known uniformly deep web with rigid span and depth $\log_2|W|$; it is an exchange-stable deep web iff its tensor-power rank is multiplicative. Multiplicativity fails for the one-qubit rank-$2$ vector $T$ ([[S0006]]), and $t_1$ is a two-qubit rank-$2$ vector with no structural reason to behave differently, so the expected answer is "no" for large $m$: then the only candidate for a hereditarily rigid deep web disappears and its exchange depth drops to that of the cheaper decompositions. A positive answer would show that a logarithmic exchange law is sharp. Finite computation at $m=2,3$ (route 05) would indicate the direction; the question is about the whole family, not a finite value.

## Evidence

`attacks/round25-exchange/03-compression.md` §3.2, Prop 3.5 and Question 3.6; `01-basis-exchange.md` Prop 2.3.

## History

- 2026-10-02 created in round 25 by agent 03.
- 2026-10-05 claimed by round 26 route 01 (`attacks/round26-towers/00-brief.md`).
