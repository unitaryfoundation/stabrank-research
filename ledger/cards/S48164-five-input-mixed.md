---
id: S48164
aliases: [S48164]
kind: theorem
title: "Five qubits with output dimensions two and sixteen have mixed rank sum at least 243"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48109, S48112, S48162, S48163]
assumes: []
concludes: []
related: [S48113]
proofs: [attacks/auto-S46744-shared-label/TRANSFER.md, attacks/auto-S46744-shared-label/verify_transfer.py, attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/verify_fibers.py, attacks/auto-S46744-shared-label/MIXED.md]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 0ef465b7dba0e4c3
---

## Statement

For every complex linear isomorphism from five qubits to outputs of dimensions 2 and 16 the sum of the 32 mixed flattening ranks is at least $3^5=243$. Equality holds for the ordinary placement of the input wires.

## Description

Assign each pair and its complementary triple a baseline total of 16. Any shortfall is covered by surpluses at contained pairs and by four-site ranks above 9. Count the 30 incidences of a pair in a triple.

## Evidence

Sections 2–4 of TRANSFER.md give the proof. The verifier also checks the incidence inequality on 15,488 integer tuples.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
