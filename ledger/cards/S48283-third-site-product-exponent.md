---
id: S48283
aliases: [S48283]
kind: theorem
title: "An unconditional exponent of 0.16283680550 for products of single-qubit stabilizers"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S41673-three-state-capture
uses: [S48040, S48282]
assumes: []
concludes: []
related: [S41673, S48041]
proofs: [attacks/auto-S41673-three-state-capture/THIRD.md, attacks/auto-S41673-three-state-capture/verify_third.py, attacks/auto-S41673-three-state-capture/ERASURE.md, attacks/auto-S41673-three-state-capture/README.md]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, restricted-model, product-states, NORM-BASED]
statement_sha: 8ac2f780aaa14d55
---

## Statement

Let $V$ be spanned by $K$ products of single-qubit stabilizer states on $n$ qubits, with all six letters allowed at each site. For $p=0.7128$ and $F=\cos^2(\pi/8)$,
$$\|P_V T^{\otimes n}\|^2\le F^n K^{1/p}.$$
If $V$ contains a vector within Euclidean distance $0\le\delta<1$ of the target, then $K\ge(1-\delta^2)^p2^{0.16283680550n}$.

## Description

Projecting a third site onto the target preserves the set of survivors of a two-site test. A mixture of the two norms removes the joint probabilities. This improves S48041 for product lists. The unrestricted approximate-rank bound stays the same.

## Evidence

THIRD.md, Sections 1–5. The interval checker counts the 36 ordered pairs, checks the averaged operators on all eight three-qubit basis vectors, and verifies the signs and margins for all three ranges of the real coordinate.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
