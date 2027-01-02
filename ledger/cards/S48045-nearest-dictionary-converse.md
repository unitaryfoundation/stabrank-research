---
id: S48045
aliases: [S48045]
kind: theorem
title: "The optimal leading count for the two nearest products is a times the extent with a quantitative remainder"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S48042-adaptive-sampling
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S48042, S41670, S48044]
proofs: [attacks/auto-S48042-adaptive-sampling/README.md, attacks/auto-S48042-adaptive-sampling/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, lower-bound, product-states, barrier]
statement_sha: 06e076d7d1a4d040
---

## Statement

Let $F=\cos^2(\pi/8)$, $b=(1-2^{-1/4})/2$ and $\theta=\log_2((1-b)/F)/\log_2((1-b)/b)$. For $R_n$ of [[S48042]], $a=(1-\delta^2)/\delta^2$, $p(z)=b^{|z|}(1-b)^{n-|z|}$ and every $c>0$,
$$
 R_n(\delta)\ \ge\ \frac{2c-F^n(1+1/a)+\sum_{z\in\mathbb F_2^n}(p(z)-c)_+^2}{c^2}.
$$
For fixed $0<\delta<1$ this dictionary requires $R_n(\delta)\ge aF^{-n}-O_\delta(n^{-1/2}2^{nh_2(\theta)})$, with $h_2(\theta)=0.198469986\ldots$.

## Description

NORM-BASED. Map the two letters isometrically to rank-one projectors with a common diagonal. The diagonal stays fixed for any total mass one, even with complex coefficients. Bound the required rank by projecting each column onto the column space. This converse applies only to the specified products.

## Evidence

Section 5, equations (6)–(8). The leading equivalence also follows from [[S41670]] and independent sampling.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
