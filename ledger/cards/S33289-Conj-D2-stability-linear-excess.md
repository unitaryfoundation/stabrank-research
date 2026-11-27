---
id: S33289
aliases: [S33289]
kind: conjecture
title: D_2-stability - near-optimal decompositions of D^m_2 (excess eps m) contain beta m terms of bounded support dimension
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
assumes: []
concludes: []
related: [S32865, S32869, S32863, S33288, S33290, S33291]
proofs: []
referees: []
superseded_by:
tags: [Dicke, second-layer, stability, open]
lean:
statement_sha: 9320983b507fe94f
---

## Statement

There are $\epsilon>0$, $\beta>0$, $w\in\mathbb N$ and $m_0$ such that for every $m\ge m_0$, every set $S$ of stabilizer states on $m$ qubits with $\sum_{|y|=2}|y\rangle\in\operatorname{span}S$ and $|S|\le\chi(D^m_2)+\epsilon m$ contains at least $\beta m$ states whose support is an affine subspace of dimension at most $w$.

## Description

The second instance of the stability hierarchy whose first instance is $W$-stability ([[S32869]]): near-optimal decompositions of the layer contain linearly many bounded pieces. By [[S33288]] it gives the layer-3 slope gap [[S33290]] ([[S33291]]), and by the cap of S33288 nothing more. It is consistent with [[S32863]] only if $\beta\le2^{w+1}(\chi(D^m_2)-\frac m2+\epsilon m+2)/m$. So if layer 2 has slope $\frac12$ it needs $\beta=O(2^w\epsilon)$, and if $\beta>2^{w+1}\epsilon$ it implies a slope above $\frac12$ at layer 2.

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.6.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
