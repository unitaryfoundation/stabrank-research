---
id: S33403
aliases: [S33403]
kind: proposition
title: for every even m >= 4, W_m has an optimal decomposition with a term whose direction space contains no vector of weight at most 2 - answers S33317 negatively
status: proved
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0030]
related: [S33317, S33314, S33316, S33000]
proofs: [attacks/round52-first-rungs/24-referee-16.md]
referees: []
superseded_by:
tags: [W-state, structure, classification, counterexample]
lean:
statement_sha: 51e66a7c0b2d3f17
---

## Statement

For every even $m\ge4$,
$$\mathbf 1_{E_m}=\sum_{j=1}^{(m-4)/2}\big(\delta_{e_{2j-1}}+\delta_{e_{2j}}\big)+\mathbf 1_{\{e_{m-3},\,e_{m-2},\,e_{m-1},\,e_{m-3}+e_{m-2}+e_{m-1}\}}+\big(\delta_{e_m}-\delta_{e_{m-3}+e_{m-2}+e_{m-1}}\big)$$
is a decomposition of $\mathbf 1_{E_m}$ into $m/2=\chi(W_m)$ stabilizer states, and the direction space of its last term is spanned by $e_{m-3}+e_{m-2}+e_{m-1}+e_m$, which has weight $4$.

## Description

At $m=4$ it reads $\mathbf 1_{E_4}=\mathbf 1_{O_3\times0}+(\delta_{0001}-\delta_{1110})$: the optimal $W_3$-decomposition $\mathbf 1_{O_3}-\delta_{111}$ with its point merged with $\delta_{e_4}$ into a line. The second term is the indicator of the odd-weight vectors supported on $\{m-3,m-2,m-1\}$, a block term of [[S33314]] with $|C|=3$. The last term is a two-point state with real phase. Optimality is [[S0030]]. So the answer to the question [[S33317]] is no at every even $m\ge4$. The decomposition of $W_6$ in [[S33000]] (line term with direction $\mathbf 1_6$) and its $H=2$ terms (directions of minimum weight $10$) are further counterexamples. Consequences: the reduction "a yes to [[S33316]] and [[S33317]] gives [[S32865]] at $K=0$" is void; [[S33314]] classifies only the weight-two-spanned terms of an optimal decomposition, and these mix with other terms. The example satisfies every clause of [[S33313]] and [[S33402]].

## Evidence

`attacks/round52-first-rungs/24-referee-16.md`, Sections 1 (c) and 2. Check: the second term is $1$ on $e_{m-3},e_{m-2},e_{m-1}$ and on $p=e_{m-3}+e_{m-2}+e_{m-1}$, the last term adds $e_m$ and cancels $p$, and the pairs cover $e_1,\dots,e_{m-4}$; the count is $\frac{m-4}2+2=\frac m2$.

## History

- 2026-11-21 created in round 52 (wave 2b) by referee line 24; refutes [[S33317]].
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). proved by a round-52 referee line; no independent referee yet.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
