---
id: S48250
aliases: [S48250]
kind: computation
title: "Mask estimate at b = 0.38832 with a face exponent of 0.36838627770"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: []
assumes: []
concludes: []
related: [S48246, S48249]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/CYCLE_MASKS.md, attacks/auto-S48242-recursive-qubits/cycle_masks.py, attacks/auto-S48242-recursive-qubits/cycle_derivative.py]
referees: []
superseded_by:
tags: [upper-bound, interpolation, certificate]
statement_sha: a6c86cbced61c3a0
---

## Statement

For every positive multiple $`\ell`$ of six, take $`m=10^9\ell`$, $`U=(10^9-1100)\ell`$, $b=0.38832$ and $`p_F=0.36838627770`$. With $`f_P,f_F`$ the Pauli and face counts of rows with a single mark in CYCLE_MASKS.md, $`\mathbb E\sum_{|y|\ge1000\ell}2^{-b f_P(y)-(b-p_F)f_F(y)}\le\operatorname{poly}(m)\exp(-10^{-13}m)`$.

## Description

The layout in S48246 is retuned with first group fraction 0.402 and new face row counts.

## Evidence

CYCLE_MASKS.md, cycle_masks.py and cycle_derivative.py. The two estimates passed on 210 and 6460 intervals. The programs check agreement of the shuffle sizes.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
