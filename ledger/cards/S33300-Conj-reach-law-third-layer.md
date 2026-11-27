---
id: S33300
aliases: [S33300]
kind: conjecture
title: reach law RL3 - some optimal decomposition of D^n_3 has average reach at most C n^(1 - theta)
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S33286]
assumes: []
concludes: []
related: [S33298, S33301, S33302, S0309]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, structure, growth-law, open]
lean:
statement_sha: db9b5c346b8ea81a
---

## Statement

There are $\theta>0$, $C$ and $n_0$ such that for every $n\ge n_0$ there is a set $T$ of $\chi(D^n_3)$ stabilizer states with $\sum_{|x|=3}|x\rangle\in\operatorname{span}T$ and $\sum_{s\in T}|N(s)|\le C\,n^{1-\theta}|T|$, where $N(s)$ is the set of coordinates not identically $0$ on the support of $s$ ([[S33286]]).

## Description

The average term vanishes identically on all but $Cn^{1-\theta}$ coordinates. By the reach inequality [[S33286]](b), $\chi(D^n_3)\ge n^\theta\chi(D^{n-1}_2)/C$: the multiplicative growth law with $\alpha=\theta$. It gives [[S33281]] ([[S33301]]), and with [[S0338]] it gives [[S0622]] ([[S33302]]). Decompositions by bounded tiles ([[S0309]], the source of the upper bounds) have bounded reach. A linear third layer forces average reach $\Theta(n)$ in every optimal decomposition. Small reach implies small dimension ($d_s\le|N(s)|$), but not conversely.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Sections 1.4 and 1.9.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
