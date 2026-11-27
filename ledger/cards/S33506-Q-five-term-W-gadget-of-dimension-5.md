---
id: S33506
aliases: [S33506]
kind: question
title: Q - is there a five-term W-gadget of dimension 5 (types (a, a-10) with 10 <= a <= 15, first (10,0,5))
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S33001]
assumes: []
concludes: []
related: [S33004, S33504, S33503, S32865, S32869, S33063]
proofs: []
referees: []
superseded_by:
tags: [W-state, structure, gadget, stability, open]
lean:
statement_sha: ba7fcc9faf2babd9
---

## Statement

Is there an $(a,a-10,5)$-gadget in the sense of [[S33001]] for some $10\le a\le15$, i.e. a gadget with five terms each of support dimension at least $5$? The first instance, $(10,0,5)$, asks for an optimal decomposition of $W_{10}$ by five stabilizer states each of support dimension at least $5$.

## Description

The first open case of [[S33004]] after [[S33504]], which excludes dimension $\ge5$ with at most four terms and dimension $\ge7$ with five. A yes raises the necessary threshold of W-stability ([[S32865]], [[S32869]], weak form [[S33063]]) from $4$ to $5$ (line 09's Theorem B). Why the slice method stops here: four states of dimension $4$ do span a point (the double quadratic lift), so a term may lie in a half $\{x_i=0\}$ while the other four slices span the target, and [[S33503]] needs dimension $F(4)+2=6$. A no would need either a five-state version of [[S33503]] at dimension $4$ together with an argument using the restriction $\{x_i=0\}$, or a non-local argument.

## Evidence

`attacks/round52-first-rungs/29-gadgets-dimension-5.md`, Section 2.

## History

- 2026-11-22 created in round 52 (wave 3) by line 29.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was high.
