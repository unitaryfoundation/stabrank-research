---
id: S48116
aliases: [S48116]
kind: proposition
title: "The two remaining triangle cases are weighted products and one is an eight-cycle"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S41561, S48114, S48115]
assumes: []
concludes: []
related: [S43105, S46740]
proofs: [attacks/auto-S46744-shared-label/LIFTS.md, attacks/auto-S46744-shared-label/verify_lifts.py]
referees: []
superseded_by:
tags: [stabilizer, tensor-rank, lower-bound]
statement_sha: d86012666e304e57
---

## Statement

The two triangle tensors in [[S48115]] are each equivalent under invertible local maps to two-by-two matrix multiplication with one entry weighted by $-1$ or $17-12\sqrt{2}$ respectively. The first is also equivalent to the sum of $|a,b\bmod 2\rangle_A|b\rangle_B|b+a\rangle_C$ over bits $a$ and integers $b$ modulo four, using addition modulo four on the last party. If $\phi$ extends to a fourth party with distances to the original three summing to $s/2$, neither triangle term in [[S48115]] is positive.

## Description

A Fourier transform on a single shared edge gives the cycle. In the extension, three shared labels of size four and a linear form at the new party generate every tensor of this size.

## Evidence

Section 5 of LIFTS.md and the checks of the weights and eight entries in verify_lifts.py.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
