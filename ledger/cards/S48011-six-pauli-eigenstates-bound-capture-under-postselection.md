---
id: S48011
aliases: [S48011]
kind: lemma
title: "A weighted criterion for T capture via six single-qubit contractions"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S0040]
assumes: []
concludes: []
related: [S41673, S42045, S43861, S42940]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [T-state, capture, Pauli, approximate-rank, NORM-BASED]
statement_sha: 889c72c02df47e3d
---

## Statement

Let $F=\cos^2(\pi/8)$ and $p>0$ be defined by $F^p+(8(1-F^2))^{-p}=3/2$. Recursively contract each term of a stabilizer list against the six Pauli eigenstates on the first remaining qubit. Assign positive weights to surviving normalized terms, unit weight to scalars and zero to vanished terms. Each branch must have at most its parent's weight, and the sum of the six child weights must be at most five times that weight. If $K$ is the sum of the original weights and $V$ the list span, then
$$
 \|P_V T^{\otimes n}\|^2\le F^n K^{1/p}.
$$

## Description

NORM-BASED. A two-dimensional inequality bounds the sum of the six powers of the normalized branch fidelities from below. For the complex component use compensating estimates for the three axes. In one remaining real variable the bound is concave in a squared coordinate and sharp at both endpoints. Apply this to contractions of an arbitrary vector in the span.

## Evidence

Sections 7.1–7.2, including the zero-probability cases. The verifier encloses $p$ in $(0.6603018384,0.6603018385)$.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
