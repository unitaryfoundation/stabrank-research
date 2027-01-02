---
id: S48010
aliases: [S48010]
kind: theorem
title: "Exponential fixed-error rank for bounded blocks under one shared Clifford"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S0040, S4550, S48007, S48008]
assumes: []
concludes: []
related: [S41673, S42940, S43861, S47921, S42121]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, restricted-model, NORM-BASED]
statement_sha: 3711e101bd74ff7d
---

## Statement

For a list with span $V$ and parameters $K,\alpha$ as in [[S48007]], put $F=\cos^2(\pi/8)$. Then
$$
 \|P_V T^{\otimes n}\|^2\le F^n K^{2\alpha}.
$$
At fixed error below one this gives a lower exponent $\log_2(1/F)/(2\alpha)$ for the number of terms when every stabilizer is a block product up to a common Clifford. For blocks of up to $1,2,3,4$ qubits this is at least $0.0557418,0.0316405,0.0169521,0.0087864$, respectively. With unbounded block sizes but at most $A\ge2$ letters per block, one can take $K=k$ and $\alpha=0.783(A+1)$.

## Description

NORM-BASED. Bound the target overlap by the coefficient sum times the maximum stabilizer overlap of [[S4550]]. Insert [[S48007]] or [[S48008]]. This improves the restricted estimate in [[S43861]] from growth exponential in $n/\log n$ to growth exponential in $n$ at fixed block size. The unrestricted fixed-error exponent is a separate problem.

## Evidence

Section 6 and the rate comparisons in the verifier.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
