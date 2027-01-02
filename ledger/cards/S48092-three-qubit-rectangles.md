---
id: S48092
aliases: [S48092]
kind: theorem
title: "Through three qubits the three-letter count is sharp even with partial rectangles at symmetric prices"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S48089, S48090, S48091]
assumes: []
concludes: []
related: [S43146, S43147, S48088]
proofs: [attacks/auto-S46744-shared-label/SMALL.md, attacks/auto-S46744-shared-label/verify_small.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication]
statement_sha: 7342a962520e37b5
---

## Statement

For $1\le b\le3$, $k\le4^b$, suppose the configuration $\sum_{i=1}^k v_i\otimes e_i\otimes e_i$ with $v_i$ products of $b$ qubit vectors degenerates to a sum of rectangles $W_{p,q}$ split at $B,C$ with arbitrary independent first vectors in each rectangle. Then, for $s\ge5/4$,
$$
 \sum_{p,q} n_{pq}(pq/2^b)^s\le (2/3)^b k .
$$
Equality holds on powers of the three-letter split.

## Description

This allows $pq<2^b$ and arbitrary identifications of the first vectors. At three qubits the average of two ordinary flattenings and the quadratic inequality limit any possible exception to 19 full pieces and two partial pieces. The remaining integer cases are ruled out by ordinary and exterior flattenings.

## Evidence

SMALL.md Sections 1 and 4. verify_small.py checks 11,550 count patterns and the orientations of the only surviving pattern. The statement needs no spectral input.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
