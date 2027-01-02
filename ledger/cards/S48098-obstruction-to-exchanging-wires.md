---
id: S48098
aliases: [S48098]
kind: theorem
title: "An equal-format wire exchange fails on all equal powers even with an arbitrary catalyst"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48097]
assumes: []
concludes: []
related: [S48094, S48095, S48096]
proofs: [attacks/auto-S46744-shared-label/PENCIL.md, attacks/auto-S46744-shared-label/verify_pencil.py]
referees: []
superseded_by:
tags: [tensor, degeneration, polynomial-multiplication]
statement_sha: dcd5b045ad4b6ef8
---

## Statement

Put $P_n$ for multiplication of polynomials of lengths $2,n$. Set $S=P_2^{\otimes 2}\otimes E_{BC}(2)$ and $T=P_8\otimes E_{AC}(2)$, both of format $(4,8,18)$. For any $N\ge1$ and nonzero $J$ there is no degeneration of $S^{\otimes N}\otimes J$ to $T^{\otimes N}\otimes J$. This still holds with different identifications of the shared input in the two pieces of the target.

## Description

The two endomorphism dimensions in [[S48097]] are four and one. Multiplicativity preserves the strict inequality after adjoining a common catalyst. The separate inequality at the specific point of [[S48095]] would give an exponent above $0.07231488$ but remains open.

## Evidence

Section 4 of PENCIL.md. The obstruction is unconditional. The integer verifier checks the two linear systems and the separate numerical implication.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
