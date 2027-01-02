---
id: S48100
aliases: [S48100]
kind: proposition
title: "Two dimension charges multiply on pencil products and add over independent blocks"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48099]
assumes: []
concludes: []
related: [S48095, S48093]
proofs: [attacks/auto-S46744-shared-label/PRODUCTS.md, attacks/auto-S46744-shared-label/verify_products.py]
referees: []
superseded_by:
tags: [tensor-rank, degeneration, matrix-pencil]
statement_sha: 83a68d42514eaf85
---

## Statement

For any $\alpha,\beta\ge0$ assign to a compressed matrix pencil with final dimensions $b,c$ the number $\alpha b+\beta c$. Multiply the numbers for a pair and add them over sums of such pairs with independent spaces on the last two legs. No degeneration from such a sum to another can increase the total.

## Description

The product charge extends to a nonnegative combination of the two flattening ranks and the projected Koszul rank. The charges include the simultaneous affine values in the four-entry test. This limits arguments using those products and the semidirect-sum bound.

## Evidence

Section 2 of PRODUCTS.md. The invariant is unconditional. The interpretation in terms of spectral prices uses the assumptions stated in PENCIL.md.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
