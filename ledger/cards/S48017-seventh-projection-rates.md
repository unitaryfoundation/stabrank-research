---
id: S48017
aliases: [S48017]
kind: theorem
title: "Unconditional restricted exponents of 0.15630997461 for product lists and 0.02479277170 for matchings"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S0040, S48012, S48016]
assumes: []
concludes: []
related: [S41673, S42045, S43861, S48014]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, restricted-model, product-states, NORM-BASED]
statement_sha: ce7c2ca410ec1753
---

## Statement

For any span of $k$ stabilizers capturing at least $1-\delta^2$ of $T^{\otimes n}$, $0\le\delta<1$, with $p$ of [[S48016]], we have $k\ge(1-\delta^2)^p 2^{rn}$ in each of the following classes.
- $r=0.15630997461$ for products of arbitrary one-qubit stabilizer states.
- $r=0.02479277170$ for products of one- and two-qubit stabilizers.
- $r=0.00844109079$ for products of arbitrary local-Clifford images of GHZ states, including singletons.

Factor supports may vary between terms.

## Description

NORM-BASED. The additional projection of [[S48016]] preserves products. To handle GHZ factors of size $m$ at cost $d_m=2-(4/5)^{m-1}$, allow intermediate states with general coefficients on the two GHZ words at cost $d_{m+1}$. This improves all three rates of [[S48012]].

## Evidence

Section 9.2 and the rational inequalities in verify.py.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
