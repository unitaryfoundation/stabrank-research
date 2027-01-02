---
id: S48015
aliases: [S48015]
kind: theorem
title: "Sharp capture also holds for larger alphabets with orthogonal residuals from a nearest product"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S48013, S48014]
assumes: []
concludes: []
related: [S41673, S42044]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, restricted-model, product-states, NORM-BASED]
statement_sha: c54f0050e75ae0d8
---

## Statement

The conclusion (17) of [[S48014]] also holds if a block uses a stabilizer alphabet containing a nearest product $s_0$ for which $s_j-\langle s_0|s_j\rangle s_0$ are mutually orthogonal over the other letters. Orthogonal direct sums and tensor products of allowed local alphabets are allowed as well.

## Description

NORM-BASED. In the H coordinates one example has $2^m$ mutually nonorthogonal letters on an $m$-qubit block. Take $|0^m\rangle$ and $(|0^m\rangle+\lambda_x|x\rangle)/\sqrt2$ for each nonzero $x$, choosing any fourth root of unity separately for each $\lambda_x$.

## Evidence

Section 8.3 constructs rank-one projectors with the required Gram matrix and a diagonal dual matrix.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
