---
id: S47981
aliases: [S47981]
kind: lemma
title: "Grouping blocks by linear span bounds the number of stabilizers required for the first Taylor coefficients"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S0300, S47974, S47975]
assumes: []
concludes: []
related: [S47976, S47977]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify.py]
referees: []
superseded_by:
tags: [symmetric, upper-bound, exponent, interpolation]
statement_sha: 23a7ead47002d226
---

## Statement

Let $c_v\le b<C\le c_{\rm sym}$, $0<r<1$, $L\ge1$ an integer and $0<\alpha<1$. Write $N_d$ for the number of $d$-dimensional subspaces of $\mathbb F_2^7$. If
$$
 \sum_{d=0}^7 N_d r^d 2^{-(C-b)L(128-2^d)} < r^{127L\alpha},
$$
then the first $\lfloor\alpha n\rfloor+1$ coefficient spaces at $v$ in [[S47974]], taken together, have stabilizer spanning exponent strictly below $c_{\rm sym}$.

## Description

Group 127 blocks by the nonzero vectors of $\mathbb F_2^7$. In the expansion of [[S47975]], collect terms by the span of the block indices that carry differences. A term of dimension $d$ costs at least $d$ powers of the Taylor variable. By subtraction, its group is a linear combination of products active on smaller or equal subspaces. Each product uses one symmetric spanning set across all active positions.

## Evidence

Section 18.1 proves the estimate. The verifier counts all subspaces by ordered bases.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
