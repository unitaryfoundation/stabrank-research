---
id: S48052
aliases: [S48052]
kind: proposition
title: "Ordering the word proposals bounds the approximate rank at 60 to 256 T copies"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S48042-adaptive-sampling
uses: [S48043, S48050]
assumes: []
concludes: []
related: [S48044, S48046, S48051]
proofs: [attacks/auto-S48042-adaptive-sampling/BASIS.md, attacks/auto-S48042-adaptive-sampling/verify_basis.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: 95c6c940e2b85d18
---

## Statement

At Euclidean error $1/2$ the rank of $T^{\otimes n}$ is at most $39328,943908,22541515,1902600024,62009413352$ at $n=60,80,100,128,150$, respectively. The last rows in BASIS.md give bounds at 200 and 256 copies too.

## Description

NORM-BASED. Break ties by independent priorities within each weight. A proposed word omitted from the basis has a representation using only earlier words. The averaged cost is a signed sum over Hamming weights. Pool two translated lists where helpful.

## Evidence

Section 3, equation (6) and the table in BASIS.md. The verifier uses rational interval bounds on both hyperbolic functions and tests the pooled error at each length.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
