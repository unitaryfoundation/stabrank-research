---
id: S48012
aliases: [S48012]
kind: theorem
title: "Unconditional fixed-error T lower exponents 0.1508437738 for product stabilizers and 0.01932657 for arbitrary matchings"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S0040, S48011]
assumes: []
concludes: []
related: [S41673, S42045, S43861, S48010, S47921]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, restricted-model, product-states, NORM-BASED]
statement_sha: 0a347b42d2bedc7b
---

## Statement

Suppose the span of $k$ stabilizer states captures at least $1-\delta^2$ of $T^{\otimes n}$, $0\le\delta<1$. With $p$ of [[S48011]], we have $k\ge(1-\delta^2)^p2^{rn}$ in the following cases:
- $r=0.1508437738$ for products of single-qubit stabilizers.
- $r=0.01932657$ for products of one- and two-qubit stabilizers.
- $r=0.00297489$ for products of local-Clifford images of GHZ states of any sizes, including singletons.

The factor supports may differ arbitrarily between terms. The conditions concern the actual terms in the T coordinates.

## Description

NORM-BASED. Singletons have one zero branch. For a specified factorization into $j$ factors, use weight $(6/5)^{n-j}$. For GHZ factors use the product of $2-(4/5)^{m-1}$ over their sizes $m$. The proofs require neither the spectral comparison nor a shared partition.

## Evidence

Section 7, with the three rate inequalities verified by rational intervals.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
