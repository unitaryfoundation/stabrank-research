---
id: S33281
aliases: [S33281]
kind: conjecture
title: the third Dicke layer has superlinear exact rank - chi(D^n_3) >= n^(1+epsilon) for some epsilon > 0 and all large n
status: stated
priority: parked
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004]
assumes: []
concludes: []
related: [S1125, S0351, S0622, S33280, S33282, S33294, S33301, S33304]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, lower-bound, open]
lean:
statement_sha: d6dadd3db018f45b
---

## Statement

There is $\epsilon>0$ such that $\chi(D^n_3)\ge n^{1+\epsilon}$ for all large $n$.

## Description

The layer-3 analog of [[S1125]], and the first open step above [[S33280]] ($\chi(D^n_3)\ge\lceil n/2\rceil$) at layer 3. It is strictly weaker than [[S0351]] (cubic) and than [[S0622]] at $k=3$. It does not reach the goal by itself.

Reductions into it: [[S33282]] (from [[S1125]], by slicing), [[S33294]] (increment law IL3, [[S33292]]), [[S33301]] (reach law, [[S33300]]), [[S33304]] (product law MW($\theta$), [[S33303]]). Each of the last three gives superlinearity at layer 3 from the linear layer 2 alone, which no statement about single decompositions of $D^m_2$ in the round-52 list does (route file, Sections 1.6 and 2).

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Sections 1.1 and 1.11.

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-24 settled but not closed. The Statement follows from [[S37385]], whose last clause gives $\chi(D^n_k)\ge n^{6/5-o(1)}$ for every fixed $k\ge2$, and also from [[S1125]] with [[S33282]]. The card is left as an open conjecture because the reduction [[S35751]] assumes it and concludes the open [[S35750]]: closing it means rewriting S35751 and deciding S35750 in the same change.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
