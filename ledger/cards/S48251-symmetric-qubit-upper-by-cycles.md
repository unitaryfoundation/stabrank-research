---
id: S48251
aliases: [S48251]
kind: theorem
title: "A common stabilizer spanning exponent below 0.38832 for symmetric qubits"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S0001, S0300, S48243, S48249, S48250]
assumes: []
concludes: []
related: [S48247, S0004, S0362]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/CYCLE_MASKS.md, attacks/auto-S48242-recursive-qubits/cycle_masks.py, attacks/auto-S48242-recursive-qubits/cycle_derivative.py]
referees: []
superseded_by:
tags: [upper-bound, interpolation, Dicke, T-state, spanning]
statement_sha: 1081a12ea6ee8121
---

## Statement

There exists $`\epsilon>0`$ such that for all $n$ the symmetric subspace of $n$ qubits lies in the span of $`O(2^{(0.38832-\epsilon)n})`$ stabilizer states. In particular $`c_T\le c_{\rm sym}<0.38832`$.

## Description

The face expansion from disjoint directed cycles lowers the cost of keeping a face site fixed. The Boolean recursion then gives the bound for the entire symmetric subspace.

## Evidence

CYCLES.md, Sections 2 and 3 of README.md and CYCLE_MASKS.md.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
