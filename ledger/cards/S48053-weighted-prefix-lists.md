---
id: S48053
aliases: [S48053]
kind: theorem
title: "Weighted approximate T lists at error one half through eighty copies"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S48042-adaptive-sampling
uses: [S48043]
assumes: []
concludes: []
related: [S48042, S48046, S48052]
proofs: [attacks/auto-S48042-adaptive-sampling/README.md, attacks/auto-S48042-adaptive-sampling/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: f9e32ba620026958
---

## Statement

At Euclidean error $1/2$, $\chi_{1/2}(T^{\otimes n})$ is at most $175,239,349,579,1363,3107,7099,36849,922436$ at $n=28,30,32,35,40,45,50,60,80$, respectively.

## Description

NORM-BASED. Split a prefix at its largest power of two. The mean over the complete block has the same inner product against every state in the following block. This reduces the choice of weights to successive quadratic minimizations over an interval.

## Evidence

Section 6 and WEIGHTED in verify.py. The columns determine all products. A single Walsh transform and dyadic weights give the squared norm certificate with rational rounding.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
