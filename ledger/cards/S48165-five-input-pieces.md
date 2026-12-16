---
id: S48165
aliases: [S48165]
kind: proposition
title: "Five-qubit product columns give at most 32m over 243 full pieces of shape two by sixteen"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48164, S48102]
assumes: []
concludes: []
related: [S48113]
proofs: [attacks/auto-S46744-shared-label/TRANSFER.md, attacks/auto-S46744-shared-label/verify_transfer.py, attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/verify_fibers.py, attacks/auto-S46744-shared-label/MIXED.md]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 57efb4aa882a1d8e
---

## Statement

Under the product-column condition of [[S48113]], $m$ columns on five qubits give at most $32m/243$ full pieces with independent spaces on the last two sides and output dimensions 2 and 16 in either order. The estimate $m(2/3)^n$ holds for products of groups of up to four qubits and groups of five with this output split.

## Description

Apply [[S48164]] to each piece separately in the coordinates of the product columns. Output identifications may differ between pieces. This leaves the split into 4 and 8 open.

## Evidence

The last part of Section 4 of TRANSFER.md sums the mixed ranks and applies the product rule.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
