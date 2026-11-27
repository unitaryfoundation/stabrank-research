---
id: S35350
aliases: [S35350]
kind: theorem
title: reduction - PG_2 (S_2(K) <= C K^beta with beta < 2) implies chi(D^n_2) >= c n^(2/beta), the milestone S1125
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S35345]
assumes: [S35347]
concludes: [S1125]
related: [S35349, S35341, S0338]
proofs: [attacks/round53-pg/04-layer-ladder.md]
referees: [attacks/round53-pg/06-referee-04.md]
superseded_by:
tags: [Dicke, second-layer, reduction, ladder]
lean:
statement_sha: 81256dfa93352a18
---

## Statement

If there are $\beta<2$ and $C$ such that every nonzero $g$ supported on the weight-$2$ layer satisfies $|\mathrm{supp}\,g|\le C\chi(g)^\beta$ ([[S35347]]), then $\chi(D^n_2)\ge(n^2/3C)^{1/\beta}$ for all $n\ge3$; hence $\chi(D^n_2)\ge n^{1+\epsilon}$ for every $\epsilon<\frac2\beta-1$ and all large $n$ ([[S1125]]).

## Description

$\delta_{n,2}$ is supported on the weight-$2$ layer with $\binom n2\ge n^2/3$ points ([[S35345]](3)), and $\frac2\beta>1$. The same holds with the group function $N_2$ in place of $S_2$ ([[S35341]]): an optimal decomposition of $\delta_{n,2}$ vanishes on the weights $6,10,\dots$ and is nonzero on all pairs.

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.4 (R2).

## History

- 2026-11-22 created in round 53 by line 04.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): [[S35347]] is deprecated, so this reduction no longer bears on an open card.
