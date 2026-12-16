---
id: S48062
aliases: [S48062]
kind: theorem
title: "A biased parity check saves at least 32 percent more terms than the optimized basis estimate"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S48042-adaptive-sampling
uses: [S48043, S48059, S48061]
assumes: []
concludes: []
related: [S48051, S48055]
proofs: [attacks/auto-S48042-adaptive-sampling/RADIAL.md, attacks/auto-S48042-adaptive-sampling/README.md, attacks/auto-S48042-adaptive-sampling/verify_radial_rate.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: 89934a6792575a28
---

## Statement

Use $H_n,L$ from [[S48059]], $Z=\xi^n-1$ and $a=(1-\delta^2)/\delta^2$ with fixed $0<\delta<1$. For $L\ge aZ$ and all sufficiently large $n$, a binary list of length $L$ has saving $S\ge1.3235H_n$. Hence
$$
 \chi_\delta(T^{\otimes n})\le
 \left\lceil\frac{a(Z+1.3235H_n/(L-1))}{1+1.3235aH_n/(L-1)}\right\rceil .
$$
The saving over rescaled independent samples is eventually at least $1.32$ times that from the optimized certificate in [[S48059]] with the same $L$ and thinning rule.

## Description

Choose fifteen soft classes above a hard class. Randomly assign words between two adjacent choices of the center to account for the last partial shell. This improves the coefficient of the savings term, leaving the leading exponent unchanged.

## Evidence

RADIAL.md Section 5 interpolates between consecutive endpoints. The verifier uses rational enclosures for the two costs and the strict lower bound in (15).

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
