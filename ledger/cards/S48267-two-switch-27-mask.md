---
id: S48267
aliases: [S48267]
kind: computation
title: "A two-switch mask estimate for b equal to 0.38677"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: []
assumes: []
concludes: []
related: [S48264, S48266]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/TWO.md, attacks/auto-S48242-recursive-qubits/TWENTY_SEVEN.md, attacks/auto-S48242-recursive-qubits/one_tilt.py, attacks/auto-S48242-recursive-qubits/one_derivative.py]
referees: []
superseded_by:
tags: [upper-bound, interpolation, certificate]
statement_sha: b275b28715dc169d
---

## Statement

For $`m=10^9\ell`$, $`U=(10^9-1100)\ell`$, $b=0.38677$ and $`p_F=0.36750482`$ the 24 face row types and the Pauli stars in TWENTY_SEVEN.md satisfy $`\mathbb E\sum_{|y|\ge1000\ell}2^{-b f_P(y)-(b-p_F)f_F(y)}\le\operatorname{poly}(m)\exp(-10^{-14}m)`$ for every positive integer $`\ell`$.

## Description

Read the multiplicities from one_tilt.py. A single positive tilt controls the five leaves at each center. Two switches let a face row vanish at four different numbers of marked leaves.

## Evidence

Section 4 of TWENTY_SEVEN.md. The Taylor check uses 603 intervals. The check by first derivatives uses 5,388 intervals and rebuilds the polynomials from the assignments.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
