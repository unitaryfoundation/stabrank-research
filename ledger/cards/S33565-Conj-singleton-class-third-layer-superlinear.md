---
id: S33565
aliases: [S33565]
kind: conjecture
title: HW - decompositions of D^n_3 by stabilizer states whose direction spaces have minimum distance >= 3 need n^(1+eps) terms
status: stated
priority: parked
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0004, S33563]
assumes: []
concludes: []
related: [S33281, S33562, S33564, S33300, S33421]
proofs: []
referees: []
superseded_by:
tags: [Dicke, third-layer, restricted-class, open]
lean:
statement_sha: a23e3b4bf65c9951
---

## Statement

There is $\epsilon>0$ such that for all large $n$, every set $T$ of stabilizer states with $\sum_{|x|=3}|x\rangle\in\operatorname{span}T$, in which the direction space of the support of every element has minimum distance at least $3$, has $|T|\ge n^{1+\epsilon}$.

## Description

The singleton-class case of [[S33281]], implied by it. Proved: $|T|\ge n-2$, and equality needs a large set of odd Hamming terms with cancelling junk ([[S33563]]). The class contains the odd Hamming terms, which have dimension $n-\log_2(n+1)-1$, full reach, and a target point in every slice and pair slice; they satisfy every counting constraint of the reach and slice-incidence routes ([[S33563]], barrier), so HW isolates the junk-cancellation problem that a proof of [[S33281]] through the reach law ([[S33300]]) must solve. It removes the large column classes that the layer-2 analyses treat, so it is a genuinely third-layer question. Open even in the weak form $|T|-n\to\infty$. A natural first case: decompositions in which a positive fraction of the terms are relabelled odd Hamming terms with arbitrary stabilizer phases. Junk tools available: [[S33564]], and phase rigidity (if $cs+c's'$ vanishes on more than $\frac34$ of a flat inside both supports, it vanishes on the whole flat; route file, Section 2 item 4).

## Evidence

`attacks/round52-first-rungs/31-quadratic-third-layer.md`, Sections 1.3, 1.5 and 2.

## History

- 2026-11-22 created in round 52 by line 31.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). .
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
