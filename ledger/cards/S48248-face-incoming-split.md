---
id: S48248
aliases: [S48248]
kind: lemma
title: "A 24-word face identity splits at every possible incoming edge"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S3600]
assumes: []
concludes: []
related: [S4315, S48242]
proofs: [attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py]
referees: []
superseded_by:
tags: [upper-bound, face-state, tensor]
statement_sha: 01d8cf530980dff1
---

## Statement

For the three-letter dictionary $(a,b,-a-b)$, the six-letter list $W$ and six four-letter lists given in cycles.py satisfy (1) of CYCLES.md at degrees two and three. The matrix of list lengths, indexed by outgoing and incoming ports, has rows $(0,3,6)$, $(3,0,6)$ and $(6,4,0)$.

## Description

The port value with one outgoing and two incoming edges splits into two contributions. This permits inclusion-exclusion over vertex-disjoint directed cycles.

## Evidence

Section 1 of CYCLES.md and the coordinate check run_local in cycles.py. Every comparison is in the ring of Eisenstein integers.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
