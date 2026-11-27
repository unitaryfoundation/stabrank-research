---
id: S35231
aliases: [S35231]
kind: question
title: DL_3 dense layer-3 law - do weighted 3-graph vectors with m vertices and at least m^(3-eta) triples have stabilizer rank at least c m^(1+eps)?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001]
assumes: []
concludes: []
related: [S35232, S34739, S35227, S33281]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, support-rank, open]
lean:
statement_sha: 0bbafe80df30d0f3
---

## Statement

Are there $\eta,\epsilon,c>0$ such that every vector $g$ supported on $\{x:|x|=3\}$, whose support (as a set of $3$-subsets of $[n]$) has $m$ vertices and at least $m^{3-\eta}$ triples, satisfies $\chi(g)\ge c\,m^{1+\epsilon}$?

## Description

The dense form of PG below $3$ ([[S34739]]); the two are equivalent ([[S35232]]) because a rank-$K$ vector supported on weight $3$ has at most $32K$ vertices. Its unit-weight complete case is superlinear $\chi(D^m_3)$ ([[S33281]]). It is implied by the layer-2 law [[S35227]] through $\beta_3\le\frac32\beta_2$ ([[S35226]]). It is the smallest statement found by round 53 line 01 that gives the superlinear third-layer support form. It does not reach [[S35211]]: sparse configurations (density $K^{-3/2}$) matter there.

## Evidence

`attacks/round53-pg/01-pg-from-E-structure.md`, Sections 1.6 and 2.

## History

- 2026-11-22 created in round 53 by line 01.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
