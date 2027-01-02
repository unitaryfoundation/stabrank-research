---
id: S48262
aliases: [S48262]
kind: computation
title: "Five Pauli pairs sharing a switch give a mask estimate at 0.38685"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: []
assumes: []
concludes: []
related: [S48260, S48259]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/SIGNED.md, attacks/auto-S48242-recursive-qubits/STARS.md, attacks/auto-S48242-recursive-qubits/stars.py, attacks/auto-S48242-recursive-qubits/star_derivative.py]
referees: []
superseded_by:
tags: [upper-bound, interpolation, certificate]
statement_sha: 47ba07b24860fb27
---

## Statement

For $`m=10^9\ell`$, $`U=(10^9-1100)\ell`$, $b=0.38685$ and $`p_F=0.367514723`$ the mask in STARS.md satisfies $`\mathbb E\sum_{|y|\ge1000\ell}2^{-b f_P(y)-(b-p_F)f_F(y)}\le\operatorname{poly}(m)\exp(-10^{-13}m)`$ for every positive integer $`\ell`$.

## Description

Shuffle one copy of each bit into centers and five copies into leaves. Use a center in all five pairs and as a switch in an extra row. One density determines both shuffle layers.

## Evidence

STARS.md and the two checks. The quadratic Taylor enclosure uses 670 intervals. The second verifier enumerates all 64 assignments to each star and uses a first derivative bound on 7,851 intervals.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
