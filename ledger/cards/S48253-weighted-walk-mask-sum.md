---
id: S48253
aliases: [S48253]
kind: computation
title: "A mask estimate at b = 0.38797 for a face exponent of 0.367796"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: []
assumes: []
concludes: []
related: [S48250, S48252]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/WALK_MASKS.md, attacks/auto-S48242-recursive-qubits/walk_masks.py, attacks/auto-S48242-recursive-qubits/walk_derivative.py]
referees: []
superseded_by:
tags: [upper-bound, interpolation, certificate]
statement_sha: 052dd8519848e880
---

## Statement

For every positive multiple $`\ell`$ of six, take $`m=10^9\ell`$, $`U=(10^9-1100)\ell`$, $b=0.38797$ and $`p_F=0.367796`$. With $`f_P,f_F`$ the Pauli and face counts of rows with a single mark in WALK_MASKS.md, $`\mathbb E\sum_{|y|\ge1000\ell}2^{-b f_P(y)-(b-p_F)f_F(y)}\le\operatorname{poly}(m)\exp(-10^{-13}m)`$.

## Description

Use 39.85% of the bits in the first group and the 29 face row types in walk_masks.py. The incidence pattern for the Pauli rows is the same as in S48250.

## Evidence

WALK_MASKS.md, walk_masks.py and walk_derivative.py. The Taylor and derivative checks used 216 and 6,910 intervals. The second program checks that the shuffle sizes agree.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
