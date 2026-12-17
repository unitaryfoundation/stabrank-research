---
id: S48173
aliases: [S48173]
kind: proposition
title: "A limit on full pieces for six inputs with a binary output"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48102, S48172, S48169]
assumes: []
concludes: []
related: [S48113]
proofs: [attacks/auto-S46744-shared-label/SIX-BINARY.md, attacks/auto-S46744-shared-label/verify_six_binary.py, attacks/auto-S46744-shared-label/audit_six_binary.cpp, attacks/auto-S46744-shared-label/FIVE-INPUTS.md, attacks/auto-S46744-shared-label/TRANSFER.md, attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/MIXED.md]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: dcea4c7dc6d78335
---

## Statement

Under the product-column assumption of [[S48113]], $M$ columns on six inputs give at most $64M/729$ full pieces with output dimensions 2 and 32 in either order. Each piece may use its own complex isomorphism. The bound $M(2/3)^n$ also holds for pieces that factor on disjoint groups, each of at most five qubits or of six with this output split, with the grouping allowed to vary among pieces.

## Description

Sum mixed ranks over the cuts. Full pieces have independent spaces at both outputs and their ranks add. Ranks and the sum over cuts multiply on disjoint tensor factors.

## Evidence

SIX-BINARY.md and the mixed flattening argument in MIXED.md, Section 1. Arbitrary entangling changes to the source columns during a degeneration are outside this bound.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
