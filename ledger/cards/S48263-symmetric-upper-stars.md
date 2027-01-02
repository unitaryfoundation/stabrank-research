---
id: S48263
aliases: [S48263]
kind: theorem
title: "One stabilizer list spans the full symmetric subspace with exponent below 0.38685"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S0001, S0300, S48243, S48259, S48262]
assumes: []
concludes: []
related: [S48261, S0004, S0362]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/SIGNED.md, attacks/auto-S48242-recursive-qubits/STARS.md, attacks/auto-S48242-recursive-qubits/stars.py, attacks/auto-S48242-recursive-qubits/star_derivative.py, attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py, attacks/auto-S48242-recursive-qubits/PAIRS.md, attacks/auto-S48242-recursive-qubits/pairs.py, attacks/auto-S48242-recursive-qubits/pressure.py, attacks/auto-S48242-recursive-qubits/forty.py, attacks/auto-S48242-recursive-qubits/FORTY.md]
referees: []
superseded_by:
tags: [upper-bound, symmetric, interpolation]
statement_sha: 87779a752c0926eb
---

## Statement

There is an $`\epsilon>0`$ such that $`O(2^{(0.38685-\epsilon)n})`$ stabilizer states suffice to span the entire symmetric subspace of $n$ qubits. In particular $`c_T\le c_{\rm sym}<0.38685`$.

## Description

Use the 40-pair face exponent as the fixed-site cost in the interpolation recursion. The five-leaf stars and the independent face rows give affine multipliers with a fixed finite range and value one at the origin.

## Evidence

STARS.md and Sections 2 and 3 of README.md. The recursion applies to the new distribution by linearity of expectation. The saving is uniform as the trial exponent decreases to the symmetric exponent.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
