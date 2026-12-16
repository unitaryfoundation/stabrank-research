---
id: S48169
aliases: [S48169]
kind: proposition
title: "Product columns give at most 32m over 243 full pieces for every five-input split"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48168, S48164, S48102, S48112]
assumes: []
concludes: []
related: [S48165, S48113]
proofs: [attacks/auto-S46744-shared-label/FIVE-INPUTS.md, attacks/auto-S46744-shared-label/five_inputs.cpp, attacks/auto-S46744-shared-label/verify_five_inputs.py, attacks/auto-S46744-shared-label/audit_five_inputs.py, attacks/auto-S46744-shared-label/TRANSFER.md, attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/MIXED.md]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 450595577a485c51
---

## Statement

Under the product-column condition of [[S48113]], $m$ columns on five qubits give at most $32m/243$ full pieces with independent output spaces. Each piece may use its own split and arbitrary invertible identification. More generally the bound is $m(2/3)^n$ whenever the full pieces factor on groups of at most five inputs up to basis changes at the two outputs. Different pieces may use different groups.

## Description

Sum the mixed ranks. Each input column costs at most 32 on five sites, and each full piece contributes at least 243. The sums multiply on tensor products.

## Evidence

The consequence in FIVE-INPUTS.md combines the two five-input cases, the one-dimensional case and the mixed flattening test.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
