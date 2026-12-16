---
id: S48046
aliases: [S48046]
kind: theorem
title: "Explicit approximate T lists at error one half through fifty copies"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S48042-adaptive-sampling
uses: [S48043]
assumes: []
concludes: []
related: [S48042, S48045]
proofs: [attacks/auto-S48042-adaptive-sampling/README.md, attacks/auto-S48042-adaptive-sampling/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: 7e2f0241de7b2766
---

## Statement

At Euclidean error $1/2$ the approximate ranks of $T^{\otimes n}$ for $n=16,20,24,28,30,32,35,40,45,50$ are respectively at most $20,42,87,176,243,351,587,1373,3116,7106$.

## Description

NORM-BASED. Each list is the image under a binary matrix of an initial segment of the nonnegative integers written in binary. The projection onto the line of the sum certifies the bound.

## Evidence

Section 6 and CODES in verify.py. Walsh transforms count the ordered pairs of each Hamming distance. The comparison uses rational enclosures.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
