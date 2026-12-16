---
id: S48058
aliases: [S48058]
kind: theorem
title: "Explicit approximate T decompositions at 100, 128 and 150 copies"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S48042-adaptive-sampling
uses: [S48053]
assumes: []
concludes: []
related: [S48052, S48056, S48057]
proofs: [attacks/auto-S48042-adaptive-sampling/README.md, attacks/auto-S48042-adaptive-sampling/LONG.md, attacks/auto-S48042-adaptive-sampling/verify_long.py, attacks/auto-S48042-adaptive-sampling/shells.cpp]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: d5d41608520a0b09
---

## Statement

At Euclidean error $1/2$ the unrestricted approximate rank of $T^{\otimes n}$ is at most $22\,370\,698$, $1\,900\,381\,471$, and $61\,988\,712\,377$ for $n=100,128,150$, respectively.

## Description

NORM-BASED. The list is a prefix of the products indexed by a binary matrix. The counts improve on [[S48052]] by $170\,817$, $2\,218\,553$ and $20\,700\,975$. The verification computes every shell of Hamming weights using a Gray permutation and evaluates the exact rational error inequality for rounded block weights.

## Evidence

LONG.md Section 2 and CASES in verify_long.py. The optional C++20 implementation and the pure Python alternative both use memory polynomial in the number of copies.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
