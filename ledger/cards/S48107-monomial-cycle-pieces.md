---
id: S48107
aliases: [S48107]
kind: proposition
title: "All-length monomial obstruction for full rectangles on products of paths or cycles"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S48100, S48103, S48086]
proofs: [attacks/auto-S46744-shared-label/MIXED.md, attacks/auto-S46744-shared-label/verify_mixed.py]
referees: []
superseded_by:
tags: [tensor-rank, degeneration, matrix-pencil]
statement_sha: bc1b473487ee7b83
---

## Statement

On a product of binary-labeled paths or cycles of the form in MIXED.md, use an arbitrary first map and monomial maps at $B,C$ in the indicated coordinates. In a limit of disjoint full rectangles with independent vectors per rectangle and sizes $p_i,q_i$, $\sum_i p_i^{v/t}q_i^{u/t}\le m_0\prod_j(\alpha b_j+\beta c_j)$. Here $b_j,c_j$ are the two factor dimensions, $m_0$ the shared multiplicity, $2\alpha+\beta=2^{v/t}$ and $\alpha+2\beta=2^{u/t}$ with both coefficients nonnegative.

## Description

The logarithms of the column norms of the first map split up to a bounded term across each rectangle orientation. If two rectangles meet a cell, two crossed entries have a product of norms comparable to the original one, contradicting their disappearance. Sum over choices of row and column coordinates.

## Evidence

Section 4 of MIXED.md. The script checks crossing witnesses for products of up to three copies of the four-letter cycle.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
