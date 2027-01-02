---
id: S47938
aliases: [S47938]
kind: theorem
title: "Matching across block types gives the T lower exponent 0.00868020028"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47920, S47922, S47924, S47930, S47931, S47932, S47933, S47936]
assumes: []
concludes: []
related: [S47912, S47921, S47937]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: f8cad6e7923fe831
---

## Statement

Under [[S47912]], for $c=4766790054119239519/549156689842000000000$ and every nonzero $n$-qubit vector $v$,
$$
  \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
$$
Thus $\chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}$ at $n\ge1$ and $0\le\delta<1$. At each fixed error below one this gives at least $2^{0.00868020028n}$ for all sufficiently large $n$ ([[S0001]], [[S0040]]).

## Description

NORM-BASED. Use 24 blocks with 25 marks and 25 blocks with 24 marks per batch. Match the two kinds by a random bijection. The numbers of marked ones must agree, so reciprocal rescalings of the two arguments cancel in the coefficient estimate. Use up to twelve steps of [[S47936]]. The result is conditional on the unchecked planar comparison [[S47912]].

## Evidence

Section 16 proves the reduction to (19). The verifier enumerates the two marked distributions and certifies both ratios on 40 pieces covering the 20 intervals.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
