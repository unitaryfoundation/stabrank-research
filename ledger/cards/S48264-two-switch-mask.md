---
id: S48264
aliases: [S48264]
kind: computation
title: "A single tilt suffices for a mask estimate at 0.38678"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: []
assumes: []
concludes: []
related: [S48262, S48259]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/TWO.md, attacks/auto-S48242-recursive-qubits/two_switches.py, attacks/auto-S48242-recursive-qubits/two_derivative.py]
referees: []
superseded_by:
tags: [upper-bound, interpolation, certificate]
statement_sha: 88ea499456d21d23
---

## Statement

For $`m=10^9\ell`$, $`U=(10^9-1100)\ell`$, $b=0.38678$ and $`p_F=0.367514723`$ the rows in TWO.md satisfy $`\mathbb E\sum_{|y|\ge1000\ell}2^{-b f_P(y)-(b-p_F)f_F(y)}\le\operatorname{poly}(m)\exp(-10^{-14}m)`$ for every positive integer $`\ell`$.

## Description

Every bit is a center. The Pauli stars share the same extra row, with a uniform subset of omissions. Conditioning independent omissions on the correct count costs only a polynomial factor. Two switches give a face row as many as four hit counts.

## Evidence

TWO.md and the checks. The Taylor enclosure takes 453 pieces and the direct derivative test takes 3,572. The latter enumerates 64 assignments at each star and all four outcomes of the face switches.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
