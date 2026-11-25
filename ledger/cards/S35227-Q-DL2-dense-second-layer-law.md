---
id: S35227
aliases: [S35227]
kind: question
title: DL_2 dense layer-2 law - do weighted graph vectors with m vertices and at least m^(2-eta) edges have stabilizer rank at least c m^(1+eps)?
status: deprecated
priority: high
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001]
assumes: []
concludes: []
related: [S35225, S35228, S1125, S0338, S32940, S40442]
proofs: [attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md]
referees: [attacks/round62-dicke-beyond-32-25/04-referee-02.md]
superseded_by: S40442
tags: [Dicke, second-layer, support-rank, open]
lean:
statement_sha: 9b953a499d431b93
---

## Statement

Are there $\eta,\epsilon,c>0$ such that every vector $g$ supported on $\{x:|x|=2\}$, with $H(g)=\{\{i,j\}:g(e_i+e_j)\ne0\}$ having $m=|\bigcup H(g)|$ vertices and $|H(g)|\ge m^{2-\eta}$ edges, satisfies $\chi(g)\ge c\,m^{1+\epsilon}$?

## Description

The dense form of PG$_2$ [[S35225]]; the two are equivalent ([[S35228]]) because a rank-$K$ vector has at most $8K$ vertices. Special cases: the unit-weight complete graph ($\chi(D^m_2)\ge cm^{1+\epsilon}$, that is [[S1125]]) and complete bipartite products $W_m\otimes W_m$ (superlinear $\gamma(m,m)$, the superlinear form of [[S0338]]). One may assume minimum degree at least half the average (by restriction). The weights are arbitrary nonzero complex numbers, and no stabilizer map is known that normalises them. So DL$_2$ is a priori stronger than S1125. The tools of round 53 line 01 (links, random-phase shadows, the weighted W law) cannot prove it: the complete graph satisfies all their inequalities at rank $\Theta(m)$. The round-52 wall ([[S32940]], thin cells) is not on its path.

## Evidence

`attacks/round53-pg/01-pg-from-E-structure.md`, Sections 1.6, 1.7 and 2.

Positively settled in Round 62 by [[S40442]] (`attacks/round62-dicke-beyond-32-25/02-direct-dicke-pg-and-layer2.md`, refereed in `attacks/round62-dicke-beyond-32-25/04-referee-02.md`): every weighted graph vector with $m$ vertices and $\ge m^{2-\eta}$ edges ($\eta < 1/3$) has $\chi(g) \ge m^{(2-\eta)\cdot 3/5 - o(1)}$ (NORM-BASED).

## History

- 2026-11-22 created in round 53 by line 01.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-25 positively settled in round 62 by [[S40442]] (`04-referee-02.md`); deprecated in favour of S40442.
