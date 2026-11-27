---
id: S33061
aliases: [S33061]
kind: theorem
title: W-stability at linear excess is equivalent to linear growth of ex_w(m) for one w and to a linear computational charge sum 2^(-dim)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33060]
assumes: []
concludes: []
related: [S32869, S33037, S33062]
proofs: [attacks/round52-first-rungs/11-w-stability-adversary.md]
referees: [attacks/round52-first-rungs/23-referee-11.md]
superseded_by:
tags: [W-state, structure, stability, reduction]
lean:
statement_sha: 3c5f38af0d70b1e8
---

## Statement

With $\mathrm{ex}_w(m)$ as in [[S33060]], the following are equivalent: (1) the statement of [[S32869]]; (2) there are $w$ and $c>0$ with $\mathrm{ex}_w(m)\ge cm$ for all large $m$; (3) there are $\epsilon,\theta>0$ and $m_0$ such that every set $S$ of stabilizer states on $m\ge m_0$ qubits with $W_m\in\operatorname{span}S$ and $|S|\le(\frac12+\epsilon)m$ has $\sum_{s\in S}2^{-\dim s}\ge\theta m$, $\dim s$ the dimension of the support.

## Description

(1)⇒(2) by counting, (2)⇒(1) by the low-term count of [[S33060]], (1)⇒(3) trivially, (3)⇒(1) because terms of dimension $>w$ carry charge $\le m2^{-w-1}$. Form (3) is line 10's basis-free WS ([[S33037]]) with the basis fixed to the computational one, so S32869 implies WS. Since linear lifting keeps the charge, (2) and (3) are the two ends of the lifting trade-off. By [[S33064]] any valid $w$ is $\ge4$.

## Evidence

`attacks/round52-first-rungs/11-w-stability-adversary.md` Section 1.2.

## History

- 2026-11-21 created in round 52 (wave 2) by line 11.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/23-referee-11.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
