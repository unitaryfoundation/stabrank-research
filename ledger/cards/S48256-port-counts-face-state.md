---
id: S48256
aliases: [S48256]
kind: theorem
title: "A face exponent below 0.367547 by counting visits to 13 pairs"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S48248, S3611, S3600]
assumes: []
concludes: []
related: [S48252, S48255]
proofs: [attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py, attacks/auto-S48242-recursive-qubits/PAIRS.md, attacks/auto-S48242-recursive-qubits/pairs.py, attacks/auto-S48242-recursive-qubits/pressure.py]
referees: []
superseded_by:
tags: [upper-bound, face-state, graph]
statement_sha: 46d5ca868c644dda
---

## Statement

For every positive integer $N$ the face state on $164N$ qubits has an exact stabilizer decomposition of size $`\operatorname{poly}(N)(9\cdot21^{13}\sqrt{1.01056})^N`$. Thus $`c_F<0.367547`$.

## Description

Use random bijections between copies of paired vertices. Group assignments by the three counts of port states along each edge and evaluate the local polynomials at square roots of the frequencies. Opposite rescalings on a matched edge cancel. Bounds on the four-port polynomials give the result.

## Evidence

Sections 1 and 3–5 of PAIRS.md. The script pressure.py checks the matrix and scalar inequalities with rational arithmetic.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
