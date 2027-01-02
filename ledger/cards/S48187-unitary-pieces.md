---
id: S48187
aliases: [S48187]
kind: proposition
title: "An all-length count for full pieces with unitary or weighted permutation identifications"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S46744-shared-label
uses: [S48102, S48185, S48186]
assumes: []
concludes: []
related: [S48173, S43146]
proofs: [attacks/auto-S46744-shared-label/UNITARY.md, attacks/auto-S46744-shared-label/verify_unitary.py, attacks/auto-S46744-shared-label/MIXED.md]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: d9b62f62d04a0418
---

## Statement

In the setting of [[S48102]], suppose that the mapped source columns stay in product form. Allow full pieces on $n$ inputs that factor on disjoint groups, each with one binary output and identified by a unitary or an independently weighted permutation. The grouping, ordering of the outputs and identifications may differ between pieces. Arbitrary invertible basis changes at either output and within each single input are allowed. With $M$ source columns the number of such pieces is at most $M(2/3)^n$.

## Description

Each column contributes at most one per cut. The sum over cuts multiplies on disjoint products and adds on pieces with independent output spaces.

## Evidence

The opening application in UNITARY.md and Section 1 of MIXED.md. This leaves unrestricted changes of basis on the common input open.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
