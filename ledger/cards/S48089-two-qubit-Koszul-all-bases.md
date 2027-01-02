---
id: S48089
aliases: [S48089]
kind: theorem
title: "Two-qubit full pieces cost at least 9/4 each in border rank for arbitrary identifications of the shared space"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S43146, S43147, S44020, S48088]
proofs: [attacks/auto-S46744-shared-label/README.md, attacks/auto-S46744-shared-label/verify.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication]
statement_sha: 10d5359d7f8793f6
---

## Statement

For $\dim A=4$, let a tensor be a sum sharing $A$ and split at $B,C$ of $x$ pieces $E_{AB}(p)\otimes E_{AC}(q)$ of shape $(1,4)$ or $(4,1)$ and $y$ of shape $(2,2)$. Each uses its own basis of $A$. Its border rank $k$ satisfies $2k\ge\max(5x+4y,3x+6y)$, hence $k\ge9(x+y)/4$.

## Description

The first inequality adds the two ordinary flattenings. For the second project $A$ generically to three dimensions and wedge once. The Koszul rank is three on each skew piece and six on each square piece, since for a square one can take slices $I,X,Z$ with $XZ-ZX$ invertible. A common projection attains these ranks simultaneously. In particular the mixture of five squares and two skew pieces has border rank at least 18 for all identifications.

## Evidence

See the proof in Section 7. The verifier performs rational elimination on each projected piece.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
