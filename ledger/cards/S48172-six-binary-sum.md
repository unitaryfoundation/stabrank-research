---
id: S48172
aliases: [S48172]
kind: theorem
title: "Six input qubits with output dimensions two and 32 have mixed rank sum at least 729"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48109, S48110, S48112, S48162, S48164, S48167, S48170, S48171]
assumes: []
concludes: []
related: [S48168]
proofs: [attacks/auto-S46744-shared-label/SIX-BINARY.md, attacks/auto-S46744-shared-label/verify_six_binary.py, attacks/auto-S46744-shared-label/audit_six_binary.cpp, attacks/auto-S46744-shared-label/FIVE-INPUTS.md, attacks/auto-S46744-shared-label/TRANSFER.md, attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/MIXED.md]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 7cae86879dd0df89
---

## Statement

For every complex isomorphism from six qubits to outputs of dimensions 2 and 32, the sum of the 64 mixed ranks is at least $3^6=729$. Ordinary placement of wires attains equality.

## Description

Partition the sites into triples and mark a site. The resulting score counts the complementary ranks, pair ranks and triple ranks. The correction for ten projections sums to at most zero. Two classes of sites suffice to bound the total score.

## Evidence

SIX-BINARY.md, Sections 1–5. The main check uses 893,595 local assignments. An independent check considers 20,358,520 multisets of the six complementary ranks.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
