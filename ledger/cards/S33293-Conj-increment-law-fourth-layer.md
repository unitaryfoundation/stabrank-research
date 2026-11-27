---
id: S33293
aliases: [S33293]
kind: conjecture
title: increment law IL4 - chi(D^n_4) >= chi(D^(n-1)_4) + eps chi(D^(n-1)_3) for all large n
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
assumes: []
concludes: []
related: [S33292, S33297, S0211, S33286]
proofs: []
referees: []
superseded_by:
tags: [Dicke, fourth-layer, growth-law, open]
lean:
statement_sha: 2f57659c7469755b
---

## Statement

There are $\epsilon>0$ and $n_0$ such that $\chi(D^n_4)\ge\chi(D^{n-1}_4)+\epsilon\,\chi(D^{n-1}_3)$ for every $n\ge n_0$.

## Description

The increment law [[S33292]] one layer up. Together with S33292 it gives $\chi(D^n_4)=\Omega(n^3)$, hence [[S0622]] at $k=4$, with no input at layer 2 beyond [[S0311]] ([[S33297]]). The straddle inequality [[S33286]](a) at $k=4$ reduces it to a coordinate of an optimal decomposition of $\delta_{n,4}$ straddled by at most $(1-\epsilon)\chi(D^{n-1}_3)$ terms.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.8.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
