---
id: S48272
aliases: [S48272]
kind: theorem
title: "The exact symmetric spanning exponent is below 0.386727"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S0001, S0300, S48243, S48266, S48271]
assumes: []
concludes: []
related: [S48270, S0004, S0362]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/REGULAR.md, attacks/auto-S48242-recursive-qubits/regular.py, attacks/auto-S48242-recursive-qubits/regular_der.py, attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py, attacks/auto-S48242-recursive-qubits/PAIRS.md, attacks/auto-S48242-recursive-qubits/pairs.py, attacks/auto-S48242-recursive-qubits/pressure.py, attacks/auto-S48242-recursive-qubits/FORTY.md, attacks/auto-S48242-recursive-qubits/TWENTY_SEVEN.md, attacks/auto-S48242-recursive-qubits/twenty_seven.py]
referees: []
superseded_by:
tags: [upper-bound, symmetric, interpolation]
statement_sha: 8493e15e18ff4395
---

## Statement

There is a constant $`\epsilon>0`$ such that a common list of $`O(2^{(0.386727-\epsilon)n})`$ stabilizer states spans the symmetric subspace on $n$ qubits. Consequently $`c_T\le c_{\rm sym}<0.386727`$.

## Description

The 27-pair graph supplies the price for fixed face sites. The strict exponential saving in the mask sum with fixed copy counts gives the result by balanced interpolation and submultiplicativity.

## Evidence

REGULAR.md and Sections 2 and 3 of README.md.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
