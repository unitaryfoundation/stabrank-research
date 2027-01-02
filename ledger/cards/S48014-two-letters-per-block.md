---
id: S48014
aliases: [S48014]
kind: theorem
title: "Sharp capture for all fifteen one-qubit pairs and for two arbitrary stabilizers per block of any size"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S0040, S48013]
assumes: []
concludes: []
related: [S41670, S41673, S42043, S42044, S44380]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, restricted-model, product-states, NORM-BASED]
statement_sha: 8fe832773a66a6e8
---

## Statement

Fix any common partition of $n$ qubits into nonempty blocks, with at most two possible stabilizer rays on each block. For the span $V$ of any list of products of those letters, writing $F=\cos^2(\pi/8)$,
$$
 \|P_V T^{\otimes n}\|^2\le F^n\dim V.
$$
The optimal exponent per T for approximation at any fixed Euclidean error in $(0,1)$ within this class is $\log_2(1/F)$.

## Description

NORM-BASED. Tensor the matrix representations in [[S48013]]. A sum of $R$ product words has matrix rank at most $R$. Apply trace duality and the Frobenius norm bound. This covers all ten pairs beyond the five in [[S42043]]. The exponent is attained with two nearest letters per qubit. No shared entangling Clifford is applied.

## Evidence

Section 8, equation (17).

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
