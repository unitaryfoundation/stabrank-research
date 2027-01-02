---
id: S48163
aliases: [S48163]
kind: lemma
title: "A tight evaluation on a triple forces a large complementary rank"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48110, S48162]
assumes: []
concludes: []
related: [S48109]
proofs: [attacks/auto-S46744-shared-label/TRANSFER.md, attacks/auto-S46744-shared-label/verify_transfer.py, attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/verify_fibers.py, attacks/auto-S46744-shared-label/MIXED.md]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 9978188ffc14857b
---

## Statement

For five input qubits with output dimensions 2 and 16, let $S$ be a pair, $i$ another site and $T$ their union. Take ranks from the two-dimensional output. If $r_S=8$, $r_T=7$ and the generic evaluation at $i$ from $W_T$ to $W_S$ has rank 5, then $r_{\bar i}\ge11$ or $r_{\bar S}\ge15$.

## Description

Two independent evaluations share a two-dimensional image. On quotienting that intersection, their induced maps have disjoint images. In the only small case left, a space of dimension 15 projects injectively to the complementary support.

## Evidence

Section 3 of TRANSFER.md gives the dimension argument for all complex isomorphisms.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
