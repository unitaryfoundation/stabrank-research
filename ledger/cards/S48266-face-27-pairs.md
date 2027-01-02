---
id: S48266
aliases: [S48266]
kind: theorem
title: "The exact face exponent is below 0.36750482 from 27 pairs"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S48248, S48256]
assumes: []
concludes: []
related: [S48259]
proofs: [attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py, attacks/auto-S48242-recursive-qubits/PAIRS.md, attacks/auto-S48242-recursive-qubits/pairs.py, attacks/auto-S48242-recursive-qubits/pressure.py, attacks/auto-S48242-recursive-qubits/FORTY.md, attacks/auto-S48242-recursive-qubits/TWENTY_SEVEN.md, attacks/auto-S48242-recursive-qubits/twenty_seven.py]
referees: []
superseded_by:
tags: [upper-bound, face-state, graph]
statement_sha: 096ff2859a7e6aae
---

## Statement

For every positive integer $N$ there is a stabilizer decomposition of $`F^{\otimes 340N}`$ with at most $`\operatorname{poly}(N)(21^{27}3^4\sqrt{1.0270001})^N`$ terms. Hence $`c_F<0.36750482`$.

## Description

When a pair has two visits, collect terms with identical output words after the shift test. To bound the local weight, compare the vector of port variables with a trial vector for the largest eigenvalue. The angle between the two vectors controls both the quadratic term and the concentration of the port masses.

## Evidence

Sections 1 through 3 of TWENTY_SEVEN.md and rational inequalities checked by twenty_seven.py.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
