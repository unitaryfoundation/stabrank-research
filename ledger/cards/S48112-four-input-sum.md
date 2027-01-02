---
id: S48112
aliases: [S48112]
kind: theorem
title: "The mixed ranks of any four-qubit isomorphism sum to at least 81"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48109, S48110, S48111]
assumes: []
concludes: []
related: [S48102, S48105]
proofs: [attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/verify_fibers.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: c3a4a96dc190de16
---

## Statement

For $n\le4$ and arbitrary complex isomorphisms $(\mathbb C^2)^{\otimes n}\to B\otimes C$, the sum over all $2^n$ ranks across $BA_S$ and $CA_{\bar S}$ is at least $3^n$. The bound is sharp and tensorizes over disjoint input groups of size at most four.

## Description

A full cut suffices by moving one qubit at a time. Otherwise use the disjoint relations of S48109 and propagate small ranks by S48110. At the balanced four-input split, complementary ranks of four force a product by S48111.

## Evidence

FIBERS.md, Sections 1–3. The verifier checks scalar inequalities and mixed ranks on all 40,346 permutations through three inputs, 8,192 sampled permutations on four inputs and 192 invertible integer matrices.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
