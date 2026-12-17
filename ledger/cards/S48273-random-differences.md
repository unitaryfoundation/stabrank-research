---
id: S48273
aliases: [S48273]
kind: computation
title: "Signed differences of mask bits give an estimate at 0.386723"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: []
assumes: []
concludes: []
related: [S48271, S48266]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/DIFFERENCES.md, attacks/auto-S48242-recursive-qubits/differences.py, attacks/auto-S48242-recursive-qubits/differences_der.py]
referees: []
superseded_by:
tags: [upper-bound, interpolation, certificate]
statement_sha: b51470595ac559ea
---

## Statement

For $`m=10^9\ell`$, $`U=(10^9-1100)\ell`$, $b=0.386723$ and $`p_F=0.36750482`$ the rows in DIFFERENCES.md satisfy $`\mathbb E\sum_{|u|\ge1000\ell}2^{-b f_P(u)-(b-p_F)f_F(u)}\le\operatorname{poly}(m)\exp(-10^{-15}m)`$ for every positive integer $`\ell`$.

## Description

Each new face multiplier uses two ordinary mask bits and 150 signed differences sampled from the pairs at the Pauli sites. Conditional on a mask and its leaf shuffle, the probability of a hit depends only on the mask density and the fraction of pairs that disagree. A relative entropy inequality handles the second quantity.

## Evidence

DIFFERENCES.md gives the proof. The Taylor verifier uses binomial probabilities on 2,034 intervals. A second verifier uses discrete Fourier sums and first derivatives on 10,485 intervals.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
