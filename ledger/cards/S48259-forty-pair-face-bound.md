---
id: S48259
aliases: [S48259]
kind: theorem
title: "The face exponent is below 0.367514723 from 40 pairs"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S48248, S48256]
assumes: []
concludes: []
related: [S48255]
proofs: [attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py, attacks/auto-S48242-recursive-qubits/PAIRS.md, attacks/auto-S48242-recursive-qubits/pairs.py, attacks/auto-S48242-recursive-qubits/pressure.py, attacks/auto-S48242-recursive-qubits/forty.py, attacks/auto-S48242-recursive-qubits/FORTY.md]
referees: []
superseded_by:
tags: [upper-bound, face-state, graph]
statement_sha: c1368bddd15a7bae
---

## Statement

For every positive $N$ there is a stabilizer decomposition of $`F^{\otimes 504N}`$ with $`\operatorname{poly}(N)(21^{40}3^6\sqrt{1.0351909})^N`$ terms or fewer. Hence $`c_F<0.367514723`$.

## Description

Omit twelve left ports in a pattern of forty pairs. Retaining the cubic term and using the relation between the quadratic and quartic coefficients sharpens the product of local bounds.

## Evidence

FORTY.md Sections 1 and 2 and forty.py. The certificate checks the port matching, matrix norms, local constants and logarithm bound in rational arithmetic.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
