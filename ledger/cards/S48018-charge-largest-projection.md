---
id: S48018
aliases: [S48018]
kind: lemma
title: "A maximum term in the Pauli projection inequality charges less for entangled factors"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S48011]
assumes: []
concludes: []
related: [S48016, S41673]
proofs: [attacks/auto-S41673-three-state-capture/GENERATORS.md, attacks/auto-S41673-three-state-capture/verify_generators.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, capture, restricted-model, lower-bound, NORM-BASED]
statement_sha: d32f82bfa1d74876
---

## Statement

Let $F=\cos^2(\pi/8)$, $0<p\le2/3$ and $C\ge0$ satisfy $(2+C)m^p+2(m/(8(m-F^2)))^p+2F^p\ge5+C$ on $[F,1]$. In the six-outcome recursion of [[S48011]] replace the sum constraint by
$$
  \sum_\sigma L_\sigma + C\max_\sigma L_\sigma\le(5+C)L,\qquad L_\sigma\le L.
$$
Then a span with initial total cost $K$ captures at most $F^n K^{1/p}$ of $T^{\otimes n}$.

## Description

NORM-BASED. In a putative failure, keep the maximum ratio between a squared overlap and its projection probability. A concavity argument reduces the needed local inequality to one real variable.

## Evidence

GENERATORS.md, Section 1. The verifier encloses the minimum for each tabulated choice.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
