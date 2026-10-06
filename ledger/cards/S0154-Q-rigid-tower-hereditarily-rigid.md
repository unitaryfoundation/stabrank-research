---
id: S0154
aliases: [S0154]
kind: question
title: is the rigid tower hereditarily rigid, i.e. chi(t_1 tensor m) = 2^m and e_min(t_1 tensor m) = m?
status: deprecated
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0006, S0100, S0105, S0140, S0150]
related: [S0106, S0153]
proofs: [attacks/round26-towers/01-tower-rank.md]
referees: []
superseded_by: S0361
tags: [exact, 2-adic, exchange, open, ground-truth]
statement_sha: 058e28e670378153
---

## Statement

For the rigid tower of [[S0105]] ($V_1^{\otimes m}$ with $t_1^{\otimes m}=\varpi^{-m}\sum_\epsilon(-1)^{m-|\epsilon|}i^{\epsilon\cdot u}$): is $\chi(t_1^{\otimes m})=2^m$ for all $m$, and is $e^{\min}(t_1^{\otimes m})=m$, i.e. is the tower's decomposition exchange-stable ([[S0150]])?

## Description

Question 3.6 of route 03. The tower is the only known uniformly deep web with rigid span and depth $\log_2|W|$; it is an exchange-stable deep web iff its tensor-power rank is multiplicative. Multiplicativity fails for the one-qubit rank-$2$ vector $T$ ([[S0006]]), and $t_1$ is a two-qubit rank-$2$ vector with no structural reason to behave differently, so the expected answer is "no" for large $m$: then the only candidate for a hereditarily rigid deep web disappears and its exchange depth drops to that of the cheaper decompositions. A positive answer would show that a logarithmic exchange law is sharp. Finite computation at $m=2,3$ (route 05) would indicate the direction; the question is about the whole family, not a finite value.

## Evidence

`attacks/round25-exchange/03-compression.md` §3.2, Prop 3.5 and Question 3.6; `01-basis-exchange.md` Prop 2.3.

Answered **no** in both clauses by [[S0361]] (round 26 route 01, `attacks/round26-towers/01-tower-rank.md` Theorem 2.2, Prop 1.3). Counterexample: $t_1\otimes t_1=-(1+i)h_1\otimes h_1+(1-i)h_2\otimes h_2+ih_3\otimes h_3$ with $h_1=\mathbf 1_{\{x_1+x_2=1\}}$, $h_2=\mathbf 1_{\{x_2=1\}}$, $h_3=(-1)^{x_2}\mathbf 1_{\{x_1=1\}}$ ($t_1$ lies in the $3$-ray span $\mathrm{span}(h_2,h_3)$; symmetric-square lemma [[S0360]]), so $\chi(t_1^{\otimes2})=3$ (lower bound by exhaustive enumeration, `scripts/r26_01_rank2spans.py`) and $\chi(t_1^{\otimes m})\le3^{\lfloor m/2\rfloor}2^{m-2\lfloor m/2\rfloor}<2^m$ for all $m\ge2$. The second clause fails independently: had $\chi$ been multiplicative, $e^{\min}(t_1^{\otimes m})=0$ by [[S0104]] since $e^{\min}(t_1)=0$.

## History

- 2026-10-02 created in round 25 by agent 03.
- 2026-10-05 claimed by round 26 route 01 (`attacks/round26-towers/00-brief.md`).
- 2026-10-05 answered (refuted) by S0361, round 26 route 01.
- 2026-10-06 coordinator review (round 26 close): status changed from `refuted` to `deprecated`, `superseded_by: S0361`, following the round-26 brief's convention for answered questions (as for S0187 -> S0421).
