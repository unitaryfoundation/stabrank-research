---
id: S35356
aliases: [S35356]
kind: theorem
title: reduction - the activity hypothesis AH_2(gamma) with gamma < 1 implies PG_2 with beta = 1 + gamma
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S35355, S33171]
assumes: [S35354]
concludes: [S35347]
related: [S1125, S35350]
proofs: [attacks/round53-pg/04-layer-ladder.md]
referees: [attacks/round53-pg/06-referee-04.md]
superseded_by:
tags: [Dicke, second-layer, reduction, ladder, transfer]
lean:
statement_sha: e214221f02422460
---

## Statement

If [[S35354]] holds with constants $C$ and $\gamma<1$, then every nonzero $g$ supported on the weight-$2$ layer satisfies $|\mathrm{supp}\,g|\le2C^{2+\gamma}\chi(g)^{1+\gamma}$; so [[S35347]] holds with $\beta=1+\gamma<2$.

## Description

[[S35355]] at $k=1$ with $T_1(K)=2K$ ([[S35346]], $b=1$): $|\mathrm{supp}\,g|\le2\sum_{s\in T}|\mathrm{act}(s)\cap C_g|\le2C|T|^{1+\gamma}\le2C(C\chi(g))^{1+\gamma}$. Composed with [[S35350]] it gives the milestone [[S1125]].

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 2.

## History

- 2026-11-22 created in round 53 by line 04.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/06-referee-04.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
