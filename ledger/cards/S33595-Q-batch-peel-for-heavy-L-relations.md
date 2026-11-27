---
id: S33595
aliases: [S33595]
kind: question
title: batch peel - in a product decomposition of W_a (x) W_b with fewer than c ab terms, can the R-factors of the terms outside some L-basis be killed by at most (1 - 4c) ceil(b/2) peels
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S33592, S33593]
related: [S33375, S33440, S33596, S0339]
proofs: []
referees: []
superseded_by:
tags: [W-state, open, product-class, two-sided]
lean:
statement_sha: 1a86d0a2ab735880
---

## Statement

Is there $c>0$ such that every decomposition $T$ of $W_a\otimes W_b$ into products $u_j\otimes v_j$ of stabilizer states ($Z_R v_j=-v_j$) with $|T|<c\,ab$ has a basis $\Lambda'$ of the span of its distinct $L$-factors such that the $v_j$ of the terms whose $L$-factor is not in $\Lambda'$ are all annihilated by a composition of at most $(1-4c)\lceil b/2\rceil$ maps of [[S33592]]?

## Description

Line 32, Section 2 (Q32a). By the batch form of [[S33593]], $|T|\ge s+\lceil a/2\rceil(\lceil b/2\rceil-s^*)$, so a yes gives $|T|\ge4c\lceil a/2\rceil\lceil b/2\rceil\ge c\,ab$, a contradiction; hence a yes implies Q18 ([[S33375]]) at $j=0$ with constant $c$, and at Schmidt rank $\le2^j$ with $2^{-j}c$. Conversely Q18 with constant $c$ makes the question vacuous, so this is a reformulation, not a weaker statement. What it isolates: [[S33593]] already forces every small decomposition to have more than $\frac{(1-c)AB}{A-1}$ terms outside every $L$-basis (many light dependent $L$-factors, as in the one-sided fake of [[S33440]] (2)); the question is whether the $R$-factors carrying those relations can be killed in batches. Fixed peel families kill a dimension-$d$ factor with probability about $2^{-d}$, so a yes must use low dimension or aligned stabilizers of those factors.

## Evidence

`attacks/round52-first-rungs/32-two-sided-products.md`, Section 2.

## History

- 2026-11-22 created in round 52 (wave 3) by line 32.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
