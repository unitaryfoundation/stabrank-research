---
id: S48255
aliases: [S48255]
kind: theorem
title: "A 12-pair walk proof of a face exponent below 0.367616672"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S48248, S48252]
assumes: []
concludes: []
related: [S48249]
proofs: [attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py, attacks/auto-S48242-recursive-qubits/PAIRS.md, attacks/auto-S48242-recursive-qubits/pairs.py]
referees: []
superseded_by:
tags: [upper-bound, face-state, graph]
statement_sha: 394d301773285089
---

## Statement

For every positive integer $N$ the face state on $152N$ qubits has an exact stabilizer decomposition of size $`O((9\cdot21^{12})^N)`$. In particular $`c_F<0.367616672`$.

## Description

Use a vertex of degree two on the left of each of four pairs. This removes the need for separate subdivision vertices. Apply the walk estimate of S48252 to the resulting 44 ports.

## Evidence

Sections 1 and 2 of PAIRS.md. The integer iteration in pairs.py checks contraction after 2048 steps.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
