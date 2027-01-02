---
id: S48170
aliases: [S48170]
kind: lemma
title: "Disjoint relations force kernel dimensions after an output restriction"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48109]
assumes: []
concludes: []
related: [S48111]
proofs: [attacks/auto-S46744-shared-label/SIX-BINARY.md, attacks/auto-S46744-shared-label/verify_six_binary.py, attacks/auto-S46744-shared-label/audit_six_binary.cpp, attacks/auto-S46744-shared-label/FIVE-INPUTS.md, attacks/auto-S46744-shared-label/TRANSFER.md, attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/MIXED.md]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: bc858de65e6994af
---

## Statement

Let $U:X\otimes Y\to B\otimes C$ be any complex linear map with $\dim B=2$, $\dim X=A$, $\dim Y=D$. If its mixed ranks on $B,X^*$ and $B,Y^*$ are at most $P\le2A$ and $f\le2D$, then
$$
       \dim\ker U\ge(2D-f)\min(A-P,(2A-P)/4).
$$

## Description

Pair the relations on the two inputs as in S48109. Put the relations on the second input in echelon form. One or two leading directions at each position give independent contributions to the input kernel.

## Evidence

Section 3 of SIX-BINARY.md proves the inequality without an injectivity assumption.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
