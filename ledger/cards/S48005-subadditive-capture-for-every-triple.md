---
id: S48005
aliases: [S48005]
kind: theorem
title: "Three-dimensional stabilizer spans capture strictly less than three times the best T fidelity"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S0040, S41670, S41819, S4550, S42740, S48002, S48003, S48004]
assumes: []
concludes: []
related: [S41673, S41671, S42042, S42741, S42742]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, approximate-rank, norm-based, sparsification]
statement_sha: 0a489a779596952e
---

## Statement

Let $F=\cos^2(\pi/8)$. For every $n$ and every three-dimensional subspace $W$ spanned by stabilizer states,
$$
              \|P_W T^{\otimes n}\|^2<3F^n.
$$
The factor three is sharp as a supremum over all $n$. If a spanning triple contains any state of squared fidelity less than $F^n$, the stronger bound $(F^{-3}+27/20)F^n<2.959 F^n$ holds.

## Description

NORM-BASED. This resolves dimension three of [[S41673]]. Use [[S4550]] and [[S42740]] for small codes and close pairs, with [[S48002]] when a third state is a nearest product. For the rest, separate by the number of nearest products. Use [[S41819]], [[S48003]], [[S48004]], a Schur complement and the partition argument of [[S41670]].

## Evidence

Section 4 proves the bound without a spectral comparison. The verifier checks all rational margins, the identity used for two nearest products and the finite phase tests.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
