---
id: S34138
aliases: [S34138]
kind: question
title: Q - is chi(W_m (x) W_m (x) W_m) >= m^(1+eps) for some eps > 0?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004]
related: [S34130, S34139, S0316, S0320]
proofs: []
referees: []
superseded_by:
tags: [W-state, Dicke, open, lower-bound]
lean:
statement_sha: c52abd6ba471f46d
---

## Statement

Does there exist $\varepsilon>0$ with $\chi(W_m\otimes W_m\otimes W_m)\ge m^{1+\varepsilon}$ for all large $m$?

## Description

By [[S34130]] a positive answer gives [[S34136]] ([[S34139]]). By [[S0316]] every term of an optimal decomposition is supported on block parities (odd, odd, odd). Trivially $\gamma(m,m)\le\chi(W_m^{\otimes3})\le\gamma(m,m)\lceil m/2\rceil$, where $\gamma(m,m)=\chi(W_m\otimes W_m)$: restrict one block to a basis vector, or use the product bound. The product of three mod-4 sieve vectors has rank at most $8$ and differs from the target only where some block weight lies in $\{5,9,\dots\}$, so only that junk carries lower-bound power. It is not known whether the answer is positive. If $\gamma(m,m)$ is linear it may well be negative.

## Evidence

`attacks/round52-first-rungs/47-fresh-quadratic-third-layer.md`, C3 and section 2.

## History

- 2026-11-22 created in round 52 by line 47.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
