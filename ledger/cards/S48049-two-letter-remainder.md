---
id: S48049
aliases: [S48049]
kind: theorem
title: "Improved remainder exponent 0.193246 for approximation by the two nearest products"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S48042-adaptive-sampling
uses: [S48045, S48048]
assumes: []
concludes: []
related: [S48042, S48044, S48046]
proofs: [attacks/auto-S48042-adaptive-sampling/BALLS.md, attacks/auto-S48042-adaptive-sampling/verify_balls.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, lower-bound, product-states, barrier]
statement_sha: d9f3f0422caae5bd
---

## Statement

For $R_n$ of [[S48042]], $\xi=\sec^2(\pi/8)$, $a=(1-\delta^2)/\delta^2$ and every fixed $0<\delta<1$,
$$
 R_n(\delta)\ \ge\ a\xi^n-O_\delta(2^{0.193246n}).
$$
At $\delta=1/2$, $R_{40}\ge1191$ and $R_{50}\ge6296$. These are bounds in the two-letter dictionary only.

## Description

NORM-BASED. Apply the rank inequality of [[S48045]] to the whole family from [[S48048]]. A binomial tail controls the lost mass and a tilted moment controls the diagonal truncation. This improves the exponent $0.198470$ in the upper estimate of the additive saving.

## Evidence

BALLS.md proves the asymptotic and finite estimates. The verifier uses integer rounding to bound the logarithms and rational arithmetic to check the finite table.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
