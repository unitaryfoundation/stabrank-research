---
id: S48104
aliases: [S48104]
kind: lemma
title: "Paired and single bit pivots for any binary alternating subspace"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S41567]
proofs: [attacks/auto-S46744-shared-label/MIXED.md, attacks/auto-S46744-shared-label/verify_mixed.py]
referees: []
superseded_by:
tags: [stabilizer, linear-algebra]
statement_sha: c974166aa3d94176
---

## Statement

Let $U$ be a binary subspace on $n$ Pauli sites with restricted form of rank $2k$ and radical of dimension $z$. Projection onto both bits of some $k$ sites and one bit on each of $z$ further sites is injective on $U$.

## Description

Select one coordinate at a time on distinct sites for the radical. Clear these coordinates in a complement and apply Cauchy–Binet to its alternating Gram matrix. Only whole pairs survive after cancellation.

## Evidence

Section 2.1 of MIXED.md and all binary spaces on up to four sites in verify_mixed.py.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
