---
id: S0144
aliases: [S0144]
kind: lemma
title: even cancellation: the number of pieces at the minimal valuation of a point is even
status: refereed
priority: archived
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0041]
related: [S0107, S0053]
proofs: [attacks/round25-exchange/03-compression.md]
referees: [attacks/round26-towers/05-referee-r25-03.md, attacks/round36-referee/referee-N36.md]
superseded_by:
tags: [exact, 2-adic, technique]
statement_sha: b03cc4683a89f288
---

## Statement

Let $t=\sum_lb_ls_l$ be any exact decomposition with $b_l\in\mathbb Q(i)$, $v=v_{1+i}$, $x\in\mathbb F_2^n$ and $m(x)=\min\{v(b_l):x\in A_l\}$. If $m(x)<v(t(x))$ (with $v(0)=\infty$), then $\#\{l:x\in A_l,\ v(b_l)=m(x)\}$ is even, in particular at least $2$.

## Description

Lemma 2.5 of route 03: divide by $\varpi^{m(x)}$ and reduce modulo $\varpi$; the residue field is $\mathbb F_2$, every unit reduces to $1$, the target and the deeper terms reduce to $0$. It sharpens "no private points" (01 Prop 3.1(2), [[S0107]]) to a parity statement at every point of a deep web, and with multiplicity $\le3$ it forces exactly two minimal pieces per point ([[S0146]]). Depth can only climb through points where the minimal pair is joined by a third piece one or two valuations higher ([[S0145]]) or through points where at least four pieces share the minimum.

## Evidence

`attacks/round25-exchange/03-compression.md` §2.2, Lemma 2.5.

Referee (round 26 route 05, `attacks/round26-towers/05-referee-r25-03.md`) §7: Correct (re-derived; no independence, minimality or integrality used).

## History

- 2026-10-02 created and proved in round 25 by agent 03.
- 2026-10-05 refereed Correct by round 26 route 05 (attacks/round26-towers/05-referee-r25-03.md).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N36.md`): Correct. Residue field $\mathbb F_2$: a sum of units is $0$ mod $\varpi$ iff their number is even. The hypothesis excludes the empty case. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
