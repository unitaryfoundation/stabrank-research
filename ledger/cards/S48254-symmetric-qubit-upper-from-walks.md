---
id: S48254
aliases: [S48254]
kind: theorem
title: "A common spanning exponent below 0.38797 for symmetric qubits"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S0001, S0300, S48243, S48252, S48253]
assumes: []
concludes: []
related: [S48251, S0004, S0362]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/WALKS.md, attacks/auto-S48242-recursive-qubits/walks.py, attacks/auto-S48242-recursive-qubits/WALK_MASKS.md, attacks/auto-S48242-recursive-qubits/walk_masks.py, attacks/auto-S48242-recursive-qubits/walk_derivative.py]
referees: []
superseded_by:
tags: [upper-bound, symmetric, interpolation]
statement_sha: 03ed7e279b74b681
---

## Statement

There exists $`\epsilon>0`$ such that for all $n$ the symmetric subspace of $n$ qubits lies in the span of $`O(2^{(0.38797-\epsilon)n})`$ stabilizer states. In particular $`c_T\le c_{\rm sym}<0.38797`$.

## Description

Use the face-state bound of S48252 in the mask calculation S48253. The balanced interpolation lemma and Boolean recursion give the strict threshold for the entire symmetric subspace, hence also for every qubit tensor power.

## Evidence

WALKS.md, Sections 2 and 3 of README.md and WALK_MASKS.md.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
