---
id: S48055
aliases: [S48055]
kind: theorem
title: "The exponent of savings with the two nearest products is at most 0.19293387109"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S48042-adaptive-sampling
uses: [S0001, S48045, S48048, S48054]
assumes: []
concludes: []
related: [S48042, S48049, S48052, S48053]
proofs: [attacks/auto-S48042-adaptive-sampling/BINOMIAL.md, attacks/auto-S48042-adaptive-sampling/verify_binomial.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, lower-bound, product-states]
statement_sha: 3328d18174939245
---

## Statement

Take any fixed Euclidean error $0<\delta<1$, $a=(1-\delta^2)/\delta^2$ and $\xi=4-2\sqrt2$. The number $R_n(\delta)$ of products of the two nearest one-qubit stabilizers needed to approximate $T^{\otimes n}$, even with arbitrary complex coefficients, satisfies
$$
 R_n(\delta)\ge a\xi^n-O_\delta(n^{-1/2}2^{0.19293387109n}).
$$
At $\delta=1/2$ the finite inequalities give $R_{50}\ge6343$ and $R_{80}\ge854387$.

## Description

Use [[S48054]] at radius $\lfloor0.125251875 n\rfloor$. The normalized masses of the matrices are controlled by two successive binomial draws. The diagonal weight decreases geometrically with the Hamming weight, so the sum at the cutoff in the trace argument retains the inverse square root of $n$. This strengthens [[S48049]] in its restricted dictionary. It gives no lower bound for arbitrary stabilizers.

## Evidence

BINOMIAL.md Sections 3–5 prove the asymptotic estimate and finite inequalities. The verifier checks the exponent with rational logarithm enclosures and all 17 trial ranks with outward rounding.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
