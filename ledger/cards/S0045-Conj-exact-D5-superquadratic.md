---
id: S0045
aliases: [S0045]
kind: conjecture
title: Superquadratic exact stabilizer rank of the fifth Dicke layer
status: stated
priority: parked
date: 2026-09-29
round: attacks/round24-k5
uses: [S0001, S0004, S0041]
related: [S0043, S0023, S0054, S0354, S41574]
tags: [Dicke, exact, lower-bound, open, milestone]
statement_sha: 82a605bc7c930d2f
---

## Statement

There is $\epsilon>0$ with $\chi(D^n_5)\ge n^{2+\epsilon}$ for all large $n$ (exact stabilizer rank).

## Description

The fixed-layer transfer [[S0354]] takes a proof of this milestone to the exact bound [[S0023]]. In the reverse direction, the Liu–Zhou bound gives only a constant lower bound through [[S41574]] at fixed weight five. The residual estimate for low-rank exact decompositions is [[S4234]]. The depth and padding issues in the original route are recorded in [[S0050]], [[S0055]] and [[S0057]].

## Evidence

`attacks/round24-k5/REPORT.md` (Net result).

## History

- 2026-10-02 card created (backfill of round 24).
- 2026-10-03 the implication to [[S0023]] is the reduction card [[S0354]] (via [[S0303]], [[S0302]]); [[S0043]] is deprecated. Reductions into this card: [[S0111]] from [[S0112]], [[S0357]] from [[S0056]], [[S0358]] from [[S0171]], [[S0359]] from [[S0157]], [[S0360]] from [[S0132]].
- 2026-11-27 Changed the priority to milestone. The exact $T$-rank goal [[S0023]] has a separate proof, and the fifth-layer question remains open.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction. Priority was milestone.
