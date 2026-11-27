---
id: S0055
aliases: [S0055]
kind: proposition
title: deep chain (Prop 10.7): depth 2L from 2L+1 pieces, so depth alone is cheap
status: refereed
priority: archived
date: 2026-09-29
round: attacks/round24-k5
uses: [S0041]
proofs: [attacks/round24-k5/10-exact.md]
referees: [attacks/round24-k5/11-referee-10.md, attacks/round36-referee/referee-N63.md]
tags: [exact, 2-adic, barrier]
statement_sha: f526b8dac91ed320
---

## Statement

For every $L$ there are $2L+1$ high pieces at multiplicity 3 whose $\mathbb Q(i)$-combination represents the indicator of a $T$-flat with 2-adic depth exactly $2L$.

## Description

Realises 06 Remark 06.3 (unit systems with $\le3$ entries per row force depth $2L$) by flats. Consequence: no bound of the form "depth $\le f(M)$" can be proved for arbitrary exact representations; it can only hold for rank-attaining (optimal) decompositions, which is Conj 10.7a ([[S0056]]) and is as hard as the goal.

## Evidence

`attacks/round24-k5/REPORT.md` (REFEREED route 11 on 10).

## History

- 2026-10-02 card created (backfill of round 24).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N63.md`): Minor. Prop 10.7 checked in full, with $L=2$ by hand. Needs $L\ge1$, as in the pointer: at $L=0$ one high piece cannot equal a $T$-flat indicator. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
