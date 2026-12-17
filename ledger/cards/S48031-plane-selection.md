---
id: S48031
aliases: [S48031]
kind: lemma
title: "An average over independent representatives bounds weighted Pauli enumerators"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S41673-three-state-capture
uses: [S48030]
assumes: []
concludes: []
related: [S41673]
proofs: [attacks/auto-S41673-three-state-capture/CHECKS.md, attacks/auto-S41673-three-state-capture/verify_checks.py]
referees: []
superseded_by:
tags: [T-state, capture, combinatorics]
statement_sha: 141a3b935f73e5ba
---

## Statement

For the $m$ lost sites of [[S48030]], assume all local images have dimension two. There is a distribution on $k$ sites admitting independent representatives in the dual quotient, with every site included with probability $k/m$. For convex costs in normalized weight, the weighted sum is bounded by the largest selected sum. With nonnegative binomial differences the latter admits a bound by counting closed subsets of a map without fixed points.

## Description

Choose an independent vector from each new plane that expands the span. The support condition bounds the number of selected sites in every score prefix. Apply separation, Jensen's inequality and the simultaneous zero count.

## Evidence

CHECKS.md, Sections 4.1 and 4.2. The argument has no dimension cutoff.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
