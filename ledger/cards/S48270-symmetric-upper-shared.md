---
id: S48270
aliases: [S48270]
kind: theorem
title: "The exact symmetric spanning exponent is below 0.386745"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S0001, S0300, S48243, S48266, S48269]
assumes: []
concludes: []
related: [S48268, S0004, S0362]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/LINKED.md, attacks/auto-S48242-recursive-qubits/linked.py, attacks/auto-S48242-recursive-qubits/linked_der.py, attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py, attacks/auto-S48242-recursive-qubits/PAIRS.md, attacks/auto-S48242-recursive-qubits/pairs.py, attacks/auto-S48242-recursive-qubits/pressure.py, attacks/auto-S48242-recursive-qubits/FORTY.md, attacks/auto-S48242-recursive-qubits/TWENTY_SEVEN.md, attacks/auto-S48242-recursive-qubits/twenty_seven.py]
referees: []
superseded_by:
tags: [upper-bound, symmetric, interpolation]
statement_sha: 60a33b54e986f62c
---

## Statement

There is a constant $`\epsilon>0`$ such that a common list of $`O(2^{(0.386745-\epsilon)n})`$ stabilizer states spans the symmetric subspace on $n$ qubits. Consequently $`c_T\le c_{\rm sym}<0.386745`$.

## Description

The 27-pair graph supplies the price for fixed face sites. The strict exponential saving in the mask sum with shared bits gives the result by balanced interpolation and submultiplicativity.

## Evidence

LINKED.md and Sections 2 and 3 of README.md.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
