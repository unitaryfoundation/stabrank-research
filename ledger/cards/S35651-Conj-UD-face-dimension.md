---
id: S35651
aliases: [S35651]
kind: conjecture
title: UD - in every decomposition of D^n_3 with K terms every term covering a triple has odd-part dimension at most C sqrt(K log K) + C
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: []
concludes: []
related: [S35652, S35653, S35654, S35650, S35655, S35656, S35657, S2303, S35500]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, dimension, uncertainty, open]
lean:
statement_sha: 19e8d5889b40519b
---

## Statement

There are $C\ge1$ and $n_0$ such that for every $n\ge n_0$, every finite set $T$ of stabilizer states with odd-weight supports and $\delta_{n,3}=\sum_{t\in T}c_tt$ (all $c_t\ne0$), and every $s\in T$ whose support contains a point of weight $3$: $\dim\mathrm{supp}\,s\le C\sqrt{|T|\log_2|T|}+C$.

## Description

The face-dimension target UD of the round-53 wave-3 brief (line 12 attacks it by [[S2303]] on faces). Duplicate check: line 12 may card the same statement.

Status of the statement after line 13: it is **equivalent** to the near-quadratic third layer [[S35652]] ($\chi(D^n_3)\ge cn^2/\log n$): padding [[S35650]] adds a covering term of dimension $n-1$ at cost $3$, so UD implies S35652 ([[S35653]]), and S35652 implies UD because every decomposition then has $C\sqrt{K\log K}\ge n$ ([[S35654]]). So UD is not a lever below the layer-2 threshold; it is CR ([[S34670]]) up to a logarithm. Its local forms (for combinations vanishing on $E$, for $\Lambda_3$-vectors, for independent or near-optimal decompositions) are false ([[S35655]]). The padding-immune forms are [[S35656]] and [[S35657]].

## Evidence

`attacks/round53-pg/00-brief-wave3.md`; `attacks/round53-pg/13-giant-web-adversary.md`, Sections 0 and 1.1.

## History

- 2026-11-22 created in round 53 by line 13 (the target of the wave-3 brief).
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
