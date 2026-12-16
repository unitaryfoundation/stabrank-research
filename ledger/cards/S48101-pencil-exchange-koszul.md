---
id: S48101
aliases: [S48101]
kind: proposition
title: "Projected rank obstruction for replicated label exchanges with smaller outputs"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48099]
assumes: []
concludes: []
related: [S48097, S48098]
proofs: [attacks/auto-S46744-shared-label/PRODUCTS.md, attacks/auto-S46744-shared-label/verify_products.py]
referees: []
superseded_by:
tags: [tensor-rank, degeneration, matrix-pencil]
statement_sha: d77627c994f6c00a
---

## Statement

If $P_2^{\otimes2}\otimes E_{BC}(l)$ degenerates to $j$ independent blocks on $B,C$ of $P_s\otimes E_{AC}(2)$, then $11l\ge3sj$. This holds for arbitrary invertible identifications on the common length-$s$ input within a block.

## Description

The source has projected rank $11l$. On each output block the Koszul kernel must lie over the line where the two projected planes meet. Injectivity of multiplication by a nonzero polynomial then forces this kernel to vanish.

## Evidence

Section 3 of PRODUCTS.md. The ranks exclude $s=8,l=2,j=1$ and also $s=15,l=4,j=1$, where both final dimensions decrease.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
