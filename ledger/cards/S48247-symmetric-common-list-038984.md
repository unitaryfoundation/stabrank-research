---
id: S48247
aliases: [S48247]
kind: theorem
title: "Exact stabilizer rank of every symmetric qubit state has upper exponent below 0.38984"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S0001, S0300, S48242, S48243, S48246]
assumes: []
concludes: []
related: [S48245, S0004, S0362]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/SHUFFLES.md, attacks/auto-S48242-recursive-qubits/shuffles.py, attacks/auto-S48242-recursive-qubits/first_derivative.py]
referees: []
superseded_by:
tags: [upper-bound, interpolation, Dicke, T-state, spanning]
statement_sha: aa9ebacc6aae5d02
---

## Statement

There exists $`\epsilon>0`$ such that for all $n$ the symmetric subspace of $n$ qubits lies in the span of $`O(2^{(0.38984-\epsilon)n})`$ stabilizer states. In particular $`c_T\le c_{\rm sym}<0.38984`$.

## Description

The new shuffles improve S48245 and give an explicit threshold below 0.390 in the recursion of Tang et al. (arXiv:2612.26983).

## Evidence

Sections 1 to 3 of README.md and the estimate in SHUFFLES.md. The comparison in compare.py uses the same layout with the original and improved face rates.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
