---
id: S48041
aliases: [S48041]
kind: theorem
title: "An unconditional exponent of 0.16216436625 for products of arbitrary single-qubit stabilizers"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48040, S48011]
assumes: []
concludes: []
related: [S41673, S48014, S48017, S48022]
proofs: [attacks/auto-S41673-three-state-capture/ERASURE.md, attacks/auto-S41673-three-state-capture/verify_erasure.py, attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, restricted-model, product-states, NORM-BASED]
statement_sha: d852e40fa8f451a8
---

## Statement

Let $V$ be spanned by $K$ products of arbitrary single-qubit stabilizer states on $n$ qubits, with all six letters allowed at each site. For $p=0.709856472$ and $F=\cos^2(\pi/8)$,
$$\|P_V T^{\otimes n}\|^2\le F^n K^{1/p}.$$
In particular, if $V$ contains a vector within Euclidean distance $0\le\delta<1$ of $T^{\otimes n}$, then $K\ge(1-\delta^2)^p2^{0.16216436625n}$.

## Description

The two-site count improves the first row of S48017, which gave 0.15630997461. Only the projection tests may be entangled. This estimate leaves the unrestricted lower bound unchanged.

## Evidence

ERASURE.md, Sections 1–5. The one-site concavity estimate is in Section 7.1 of README.md. The rational verifier checks the six-letter count, both slopes of the linear estimate, the signs of the quadratic coefficients, the endpoints of the two larger intervals and the conversion to a binary exponent.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
