---
id: S35228
aliases: [S35228]
kind: theorem
title: reduction - the dense layer-2 law DL_2 (S35227) holds iff PG_2 (S35225) holds
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S35221]
assumes: [S35227]
concludes: [S35347]
related: [S35226, S35232]
proofs: [attacks/round53-pg/01-pg-from-E-structure.md]
referees: [attacks/round53-pg/05-referee-01.md]
superseded_by:
tags: [second-layer, support-rank, reduction]
lean:
statement_sha: 6e758dfab2070d1d
---

## Statement

The statement of [[S35227]] (for some $\eta,\epsilon,c>0$) holds if and only if the statement of [[S35225]] (for some $\beta<2$ and $C$) holds. More precisely, DL$_2$ with $(\eta,\epsilon,c)$ gives PG$_2$ with $\beta=\max(\frac2{1+\epsilon},2-\eta)$; and PG$_2$ with $\beta<2$ gives DL$_2$ with $\eta=\frac{2-\beta}2$ and $\epsilon=\frac{2-\beta}{2\beta}$.

## Description

($\Rightarrow$) A vector of rank $K$ has $m\le8K$ vertices ([[S35221]]). If it has $e\ge m^{2-\eta}$ edges, then $K\ge cm^{1+\epsilon}$ and $e\le m^2\le(K/c)^{2/(1+\epsilon)}$. Otherwise $e<(8K)^{2-\eta}$. ($\Leftarrow$) $K\ge(e/C)^{1/\beta}\ge(m^{2-\eta}/C)^{1/\beta}$, and $\frac{2-\eta}\beta>1$. Both directions are proved. `assumes`/`concludes` record the direction DL$_2\Rightarrow$PG$_2$; the converse is in the statement.

## Evidence

`attacks/round53-pg/01-pg-from-E-structure.md`, Section 1.6, Theorem 1.8.

## History

- 2026-11-22 created in round 53 by line 01.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/05-referee-01.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): [[S35227]] is deprecated, so this reduction no longer bears on an open card.
