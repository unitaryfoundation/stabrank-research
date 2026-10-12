---
id: S0066
aliases: [S0066]
kind: conjecture
title: WHC (Conj 3.7): weighted restricted matrices have no tiny nonzero eigenvalue
status: stated
priority: parked
date: 2026-09-29
round: attacks/round24-k5
uses: [S0040, S0041]
related: [S0059, S0046]
tags: [capture, open, restatement-risk]
statement_sha: f3125a790d6d2785
---

## Statement

For every family of at most $n^{2+\epsilon}$ stabilizer states there are a basis and a threshold $T\le n^{3/5-2\epsilon}$ such that the weighted restricted matrix $K$ (05 Thm 3.1, the weighted restricted spectral frame) has no eigenvalue in $(0,n^{-3+2\epsilon})$.

## Description

WHC implies the goal. Coordinator's caution: like round 23's Conj 2.3 it is close to a restatement of the goal (the residual (R\*\*) in spectral form). The concrete open parts are (E1) band near-cancellation and (E2) $2^{-T}$-deep dependence among uncarved high pieces. Cor 3.3: polynomial ill-conditioning of any exponent already gives $n^5/\mathrm{polylog}$, so only $2^{-T}$-deep ill-conditioning matters at $k=5$.

## Evidence

`attacks/round24-k5/REPORT.md` (Route 05 hand-back).

## History

- 2026-10-02 card created (backfill of round 24).
- 2026-10-03 the implication to the goal is carded as [[S0361]], status `stated`: route 05's Theorem 3.1 is unrefereed.
- 2026-10-12 parked by the coordinator (ledger review), together with [[S0361]]: its only link to the goal is the unproved reduction S0361, and no round since the Dicke draft has worked on WHC. Unpark if S0361 is proved.
