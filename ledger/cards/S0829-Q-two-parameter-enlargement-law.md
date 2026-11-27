---
id: S0829
aliases: [S0829]
kind: question
title: Q - two-parameter enlargement law - relaxed exponent C0 n^a M^b with a + 2b < 1 at dimension (nM)^C?
status: stated
priority: parked
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0741]
related: [S0746, S0634, S0631, S0828, S0830]
proofs: []
referees: [attacks/round29-depth/18-referee-11.md]
superseded_by:
tags: [question, relaxed, enlargement, round29]
statement_sha: 09dfb69b2ba8ce64
---

## Statement

Are there $C,C_0\ge1$ and $a,b\ge0$ with $a+2b<1$ such that for every $n$ and every stabilizer-spanned $V\subseteq\mathbb Q(i)^{2^n}$ of dimension $M$ some stabilizer-spanned $V'\supseteq V$ with $\dim V'\le(nM)^C$ has $\varpi^{e}L_V\subseteq L_S(V')$, $e=\lceil C_0n^aM^b\rceil$?

## Description

The weakest universal form known to suffice ([[S0830]]): route 01's criterion $a+2b<1$ ([[S0634]]) with any fixed enlargement exponent $C$. A positive answer to route 07's [[S0746]] (the case $b=0$, $a=1-\delta$) or to [[S0828]] is a positive answer here. Its $V'=V$ case ($a_{\max}(V)\le C_0n^aM^b$) implies [[S0634]]'s hypothesis.

## Evidence

`attacks/round29-depth/11-enlargement.md` Definition A.0, Proposition A.1(1).

## History

- 2026-10-10 created in round 29 by route 11.
- 2026-10-10 checked by round 29 route 18 (`attacks/round29-depth/18-referee-11.md` Section 9): well-formed; Description "is S0634's hypothesis" corrected to "implies".
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
