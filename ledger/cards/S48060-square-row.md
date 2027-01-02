---
id: S48060
aliases: [S48060]
kind: lemma
title: "A square of sign monomials bounds the gain from a last parity check"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S48042-adaptive-sampling
uses: []
assumes: []
concludes: []
related: [S48050, S48057]
proofs: [attacks/auto-S48042-adaptive-sampling/RADIAL.md]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: 0ca138749b3a5124
---

## Statement

Let $K$ be a binary subspace with nonnegative weights $w$ vanishing at zero. Label positions by distinct nonzero words of $K$ and allow additional dummy positions. Take nonnegative coefficients $v(S)$ indexed by subsets of the positions, with $\sum_S v(S)^2\le1$. Assume that between any two indices with positive coefficients the real words in the symmetric difference are independent. For a set $D$ of real positions put $f(D)=\sum_S v(S)v(S\triangle D)$. Then
$$
 \max_y\sum_{x\in K}-(-1)^{y\cdot x}w(x)
 \ \ge\sum_{D\ne\emptyset}(-1)^{|D|+1}f(D)\,w\left(\sum_{i\in D}x_i\right)
$$
with the sum over real positions only.

## Description

The auxiliary square can give singleton bias to more words than a binary basis has room for. A dummy sign allows a class to have a variable number of words.

## Evidence

RADIAL.md Section 3 proves this by averaging the square against the weighted sum of signs and using orthogonality.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
