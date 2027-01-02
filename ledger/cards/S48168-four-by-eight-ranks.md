---
id: S48168
aliases: [S48168]
kind: theorem
title: "Five input qubits with output dimensions four and eight have mixed rank sum at least 243"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48109, S48110, S48111, S48112, S48162, S48167]
assumes: []
concludes: []
related: [S48164]
proofs: [attacks/auto-S46744-shared-label/FIVE-INPUTS.md, attacks/auto-S46744-shared-label/five_inputs.cpp, attacks/auto-S46744-shared-label/verify_five_inputs.py, attacks/auto-S46744-shared-label/audit_five_inputs.py, attacks/auto-S46744-shared-label/TRANSFER.md, attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/MIXED.md]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 87fffc0a28eed322
---

## Statement

For every complex isomorphism from five qubits to outputs of dimensions 4 and 8, the 32 mixed ranks sum to at least $3^5=243$. Equality holds for the ordinary placement of wires.

## Description

The count combines polynomial relations, an edge count on the binary cube and constraints from generic evaluations. It is independent of the matrix multiplication and spectral inputs.

## Evidence

FIVE-INPUTS.md gives the proof. The standalone C++17 check enumerates 435,897 multisets of five site types. The independent CP-SAT model also excludes totals through 242.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
