---
id: S48274
aliases: [S48274]
kind: theorem
title: "The exact symmetric spanning exponent is below 0.386723"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S0001, S0300, S48243, S48266, S48273]
assumes: []
concludes: []
related: [S48272, S0004, S0362]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/DIFFERENCES.md, attacks/auto-S48242-recursive-qubits/differences.py, attacks/auto-S48242-recursive-qubits/differences_der.py, attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py, attacks/auto-S48242-recursive-qubits/PAIRS.md, attacks/auto-S48242-recursive-qubits/pairs.py, attacks/auto-S48242-recursive-qubits/pressure.py, attacks/auto-S48242-recursive-qubits/FORTY.md, attacks/auto-S48242-recursive-qubits/TWENTY_SEVEN.md, attacks/auto-S48242-recursive-qubits/twenty_seven.py]
referees: []
superseded_by:
tags: [upper-bound, symmetric, interpolation]
statement_sha: ae6ae0e3a433b4b3
---

## Statement

There is a constant $`\epsilon>0`$ such that a common list of $`O(2^{(0.386723-\epsilon)n})`$ stabilizer states spans the symmetric subspace on $n$ qubits. Consequently $`c_T\le c_{\rm sym}<0.386723`$.

## Description

The graph of 27 vertex pairs gives the upper exponent 0.36750482 for the face state. Combining this with S48273 and balanced interpolation proves the strict inequality for the entire symmetric subspace.

## Evidence

See DIFFERENCES.md and Sections 2 and 3 of README.md.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
