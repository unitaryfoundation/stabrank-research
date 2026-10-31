---
id: S0057
aliases: [S0057]
kind: question
title: exchange / optimality lemma for rank-attaining exact decompositions
status: stated
priority: parked
date: 2026-09-29
round: attacks/round24-k5
uses: [S0041, S0055]
related: [S0056, S0045, S4234]
tags: [exact, 2-adic, open]
statement_sha: 4687f444992fd0e7
---

## Statement

Find a structural constraint satisfied by every rank-attaining (minimal-$M$) exact decomposition $\mathbf 1_{\Lambda_5}=\sum b_l\tau_l\mathbf 1_{A_l}$ that is violated by the deep chains of [[S0055]]: e.g. an exchange lemma showing that a locally deep configuration can be replaced by one with fewer pieces, or that minimality forces bounded local depth.

## Description

The "Next if resumed" item of round 24 and the only concrete handle on the exact residual [[S0054]]: class theorems ([[S0052]], [[S0053]]) bound shallow or structured decompositions, the deep chain shows unstructured depth is free, so what is left is that *optimal* decompositions cannot afford depth. Related residuals from route 09: (R1) phase-split cells with many covers ($\mathbb Z_4$ ladder / Kerdock type), which in the exact setting must be locally deep (a multi-point $E(h)$ question, [[S0039]]); (R2) $\ge N/\mathrm{polylog}$ low triple intersections.

## Evidence

`attacks/round24-k5/REPORT.md` (Net result, Route 09 and 10 hand-backs).

## History

- 2026-10-02 card created (backfill of round 24).
- 2026-10-12 parked by the coordinator (ledger review): not a well-posed statement ("find a structural constraint"); its content is carried by the sharp open forms [[S0925]], [[S0727]] and [[S1726]].
- 2026-10-31 The sealed question invokes nothing of S0054, only motivation in prose. Edge dropped, S4234 kept as context; attacks/round36-referee/Y7-report.md.
