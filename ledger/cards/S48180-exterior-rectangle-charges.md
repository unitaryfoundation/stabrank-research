---
id: S48180
aliases: [S48180]
kind: lemma
title: "A single exterior matrix charges every piece of a rectangular semidirect sum"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: []
assumes: []
concludes: []
related: [S48090, S48091]
proofs: [attacks/auto-S46744-shared-label/RECTANGLES.md, attacks/auto-S46744-shared-label/verify_rectangles.py, attacks/auto-S46744-shared-label/audit_rectangles.py, attacks/auto-S46744-shared-label/SMALL.md, attacks/auto-S46744-shared-label/ASYMMETRIC.md]
referees: []
superseded_by:
tags: [tensor, matrix-multiplication, degeneration, lower-bound]
statement_sha: 4efaf3159402e5b5
---

## Statement

Let a tensor of border rank at most $k$ degenerate to a sum of $W_{p,q}$ with independent first vectors within each piece and disjoint direct summands at the last two legs. For every pair $P,Q$ of positive integers, $\sum n_{pq} K_{P,Q}(p,q)\le k$, with the charges in equations (2) and (3) of RECTANGLES.md. When $p\ge P$ or $q\ge Q$ the charge is $(P+Q-1)\min(1,p/P,q/Q)$. The first vectors of different pieces can use unrelated bases.

## Description

The same projection of the shared leg gives all the block rank bounds at once. For smaller rectangles an exterior power decomposition gives a sum of rectangular ranks over the degrees on a smaller subspace.

## Evidence

RECTANGLES.md, Section 2, proves maximum rank for the projected Hankel matrix at every exterior degree. The audit also tests 385 matrices modulo two.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
