---
id: S48109
aliases: [S48109]
kind: lemma
title: "Disjoint input groups constrain the row relations of an isomorphism"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S48102, S48105]
proofs: [attacks/auto-S46744-shared-label/FIBERS.md, attacks/auto-S46744-shared-label/verify_fibers.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: 95c89bfd0f3b354e
---

## Statement

For an isomorphism from a tensor product to $B\otimes C$ with $\dim B=b$, choose one row relation on each of $b$ disjoint input groups. The tensor determinant of their $b$ rows is zero. For $b=2$, if two disjoint groups have nonzero relations then all of these have a common one-dimensional direction in $B^*$. The ranks across $B$ and either input group are at least $3/2$ times that group's input dimension.

## Description

A row relation vanishes for every choice of the unused inputs. Apply each row of the isomorphism to the alternating tensor sum. Substitution pairs the terms with opposite signs. For two rows the conclusion follows by purity of equal nonzero simple tensors, followed by a kernel dimension bound.

## Evidence

FIBERS.md, Section 1.1, equations (3) and (4).

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
