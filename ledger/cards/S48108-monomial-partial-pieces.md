---
id: S48108
aliases: [S48108]
kind: proposition
title: "Cycle bound for partial rectangles under a product estimate on column norms"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S48107, S48092, S48093]
proofs: [attacks/auto-S46744-shared-label/MIXED.md, attacks/auto-S46744-shared-label/verify_mixed.py]
referees: []
superseded_by:
tags: [tensor-rank, degeneration, matrix-pencil]
statement_sha: 9ca36915ddd90fde
---

## Statement

On products of cycles in S48107, allow disjoint partial rectangles with independent vectors within each. Assume the first-map column norms are uniformly comparable to a positive product of one-coordinate weights. Then $\sum_i p_i^{v/t} q_i^{u/t}\le m\max(1,K)^n$ with $K=(2^{u/t}+2^{v/t})/3$ and $m$ the input row count.

## Description

For a binary set $E$, retaining each coordinate independently with probability $x$ gives expected projection size at least $|E|^{\log_2(1+x)}$. The product condition keeps the projected cells disjoint between rectangles.

## Evidence

Section 5 of MIXED.md gives the induction and the sum over rectangles.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
