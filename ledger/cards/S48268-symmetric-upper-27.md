---
id: S48268
aliases: [S48268]
kind: theorem
title: "The exact symmetric spanning exponent is below 0.38677"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S0001, S0300, S48243, S48266, S48267]
assumes: []
concludes: []
related: [S48265, S0004, S0362]
proofs: [attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py, attacks/auto-S48242-recursive-qubits/PAIRS.md, attacks/auto-S48242-recursive-qubits/pairs.py, attacks/auto-S48242-recursive-qubits/pressure.py, attacks/auto-S48242-recursive-qubits/FORTY.md, attacks/auto-S48242-recursive-qubits/TWENTY_SEVEN.md, attacks/auto-S48242-recursive-qubits/twenty_seven.py, attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/TWO.md, attacks/auto-S48242-recursive-qubits/one_tilt.py, attacks/auto-S48242-recursive-qubits/one_derivative.py]
referees: []
superseded_by:
tags: [upper-bound, symmetric, interpolation]
statement_sha: 90d286551ff5eb59
---

## Statement

There is a constant $`\epsilon>0`$ such that one list of $`O(2^{(0.38677-\epsilon)n})`$ stabilizer states spans the symmetric subspace on $n$ qubits. In particular $`c_T\le c_{\rm sym}<0.38677`$.

## Description

Use balanced interpolation at six Pauli rays and eight face rays. Fixed face sites cost the 27-pair rate. The strict exponential saving in the mask sum bounds the common list size by submultiplicativity.

## Evidence

TWENTY_SEVEN.md and the recursion in Sections 2 and 3 of README.md.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
