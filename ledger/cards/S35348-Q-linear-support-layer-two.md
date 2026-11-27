---
id: S35348
aliases: [S35348]
kind: question
title: linear support rank at layer 2 - is chi(g) >= c |supp g| for every vector g supported on the weight-2 layer (S_2(K) <= C K)?
status: stated
priority: parked
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S35340]
assumes: []
concludes: []
related: [S0338, S35347, S35346, S0320]
proofs: []
referees: []
superseded_by:
tags: [Dicke, second-layer, support-rank, ladder, open]
lean:
statement_sha: a01a96daccb67910
---

## Statement

Is there $c>0$ such that every nonzero $g\in\mathbb C^{2^n}$ (any $n$) supported on $\{x:|x|=2\}$, with arbitrary coefficients, satisfies $\chi(g)\ge c\,|\mathrm{supp}\,g|$?

## Description

The layer-2 analogue of the exact layer-1 statement ([[S35346]], $c=\frac12$ there); PG$_2(1)$ in the notation of [[S35340]]. A yes gives [[S0338]] ($\chi(D^n_2)\ge c\binom n2$, [[S35351]]) and hence [[S35347]]. It is stronger than S0338, which concerns the vectors $\delta_{n,2}$ only (and, by [[S0320]], $W_m\otimes W_m$). Necessary: $\chi(W_a\otimes W_b)\ge cab$ for all $a,b$, and $c\le\frac14$ from $W_2\otimes W_2$-blocks ($\chi(W_{2a}\otimes W_{2b})\le ab$, support $4ab$).

## Evidence

`attacks/round53-pg/04-layer-ladder.md`, Section 1.4 (R3).

## History

- 2026-11-22 created in round 53 by line 04.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`).
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
