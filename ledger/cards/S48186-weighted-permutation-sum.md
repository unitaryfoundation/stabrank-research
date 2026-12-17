---
id: S48186
aliases: [S48186]
kind: proposition
title: "The same sharp rank sum for permutations with independent nonzero weights"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S46744-shared-label
uses: [S48185]
assumes: []
concludes: []
related: [S48172]
proofs: [attacks/auto-S46744-shared-label/UNITARY.md, attacks/auto-S46744-shared-label/verify_unitary.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 5df612883f77377f
---

## Statement

For a permutation of the binary strings of length $n$ with arbitrary nonzero complex weights on the columns and output dimensions $2$ and $2^{n-1}$, the sum of the mixed ranks of [[S48185]] is at least $3^n$. Equality holds exactly when the map factors into independent maps sending a single input to the binary output and the remaining inputs to the other output.

## Description

Each cut is a weighted incidence matrix with two parts and possible columns with only one entry. Removing weights maximizes the dimension of the kernel on the row side. A cut of rank one at the routed input forces the remaining weights to factor.

## Evidence

UNITARY.md, Section 5.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
