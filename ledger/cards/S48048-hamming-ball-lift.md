---
id: S48048
aliases: [S48048]
kind: lemma
title: "A Hamming ball and its cumulative sums give a family of low-rank matrices"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S48042-adaptive-sampling
uses: [S0001, S48045]
assumes: []
concludes: []
related: [S48042, S41670]
proofs: [attacks/auto-S48042-adaptive-sampling/BALLS.md, attacks/auto-S48042-adaptive-sampling/verify_balls.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, lower-bound, product-states]
statement_sha: 37588e6940fe70f1
---

## Statement

Put $C(z)=(1+z)/(1-z)$, $f_j(x)=[z^{m-|x|}] C(z)^j/(1-z)$ on the binary cube of dimension $n$, $0\le 2m<n$, $\rho=1/\sqrt2$, $t=(1-\rho)/(1+\rho)$ and $K_d=\sum_{j\ge0}\sum_x\rho^j f_j(x)f_j(x+y)$ for $|y|=d$, where $x$ runs over the cube. Then
$$
 (1+\rho)(tK_d-K_{d+1})=[z^m u^m](z+u)^d(1+zu)^{n-1-d}\ge0
$$
for $0\le d<n$. In particular $K_d/K_0\le t^d$.

## Description

NORM-BASED. A geometric series gives the denominator $(1+\rho)[t(1+zu)-(z+u)]$. Each function provides a diagonal for a matrix of rank at most the number of products in the two-letter approximation. The recurrence bounds the sum of the weighted off-diagonal squared norms.

## Evidence

Equation (4) of BALLS.md. The code checks 31,305 coefficient identities by direct enumeration of Hamming sphere intersections.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
