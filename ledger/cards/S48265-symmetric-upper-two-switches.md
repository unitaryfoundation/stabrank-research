---
id: S48265
aliases: [S48265]
kind: theorem
title: "The exact symmetric spanning exponent is below 0.38678"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S0001, S0300, S48243, S48259, S48264]
assumes: []
concludes: []
related: [S48263, S0004, S0362]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/TWO.md, attacks/auto-S48242-recursive-qubits/two_switches.py, attacks/auto-S48242-recursive-qubits/two_derivative.py, attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py, attacks/auto-S48242-recursive-qubits/PAIRS.md, attacks/auto-S48242-recursive-qubits/pairs.py, attacks/auto-S48242-recursive-qubits/pressure.py, attacks/auto-S48242-recursive-qubits/forty.py, attacks/auto-S48242-recursive-qubits/FORTY.md]
referees: []
superseded_by:
tags: [upper-bound, symmetric, interpolation]
statement_sha: bbf251cccda25899
---

## Statement

For some $`\epsilon>0`$, a single list of $`O(2^{(0.38678-\epsilon)n})`$ stabilizer states spans the symmetric subspace of $n$ qubits. Consequently $`c_T\le c_{\rm sym}<0.38678`$.

## Description

Apply balanced interpolation at six Pauli rays and eight face rays. The mask with two switches uses affine multipliers equal to one at the origin. Its strict exponential saving gives the result by submultiplicativity.

## Evidence

TWO.md and the recursion in Sections 2 and 3 of README.md.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
