---
id: S48166
aliases: [S48166]
kind: lemma
title: "A bound on degrees and independent coefficient rows in a matrix pencil"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48110]
assumes: []
concludes: []
related: [S48162]
proofs: [attacks/auto-S46744-shared-label/FIVE-INPUTS.md, attacks/auto-S46744-shared-label/five_inputs.cpp, attacks/auto-S46744-shared-label/verify_five_inputs.py, attacks/auto-S46744-shared-label/audit_five_inputs.py, attacks/auto-S46744-shared-label/TRANSFER.md, attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/MIXED.md]
referees: []
superseded_by:
tags: [tensor-rank, lower-bound]
statement_sha: 2562a853e34829c8
---

## Statement

Let $M+tN$ be a complex matrix pencil of size $p$ by $z$, with generic rank $a$, zero joint kernel and images together spanning the target. There is a basis of its polynomial left relations with independent leading coefficients. Its $p-a$ degrees are positive and sum to at most $2a-z$. All coefficient rows of all its basis elements are linearly independent.

## Description

A dependence among coefficient rows would give a Laurent polynomial solution whose negative part contradicts the independent leading coefficients.

## Evidence

Section 2 of FIVE-INPUTS.md constructs the basis, proves independence and counts dimensions against the kernels of two evaluations.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
