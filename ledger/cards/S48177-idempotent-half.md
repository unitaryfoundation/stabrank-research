---
id: S48177
aliases: [S48177]
kind: lemma
title: "A rank-one idempotent above half the dimension of a product of matrix algebras"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S48175]
proofs: [attacks/auto-S46744-shared-label/REGISTERS.md, attacks/auto-S46744-shared-label/verify_registers.py]
referees: []
superseded_by:
tags: [tensor, degeneration, polynomial-multiplication]
statement_sha: 504b3834981f9caf
---

## Statement

If a unital complex subalgebra $J\subseteq\bigoplus_a\operatorname{End}(V_a)$ has no idempotent of total rank one, then $\dim J\le\frac12\sum_a(\dim V_a)^2$.

## Description

Split the identity into orthogonal primitive idempotents. Bound the diagonal corners by simultaneous triangularization and the two directions between distinct corners by the trace pairing.

## Evidence

REGISTERS.md, Section 5.1, using the elementary triangularization argument of Section 3.2.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
