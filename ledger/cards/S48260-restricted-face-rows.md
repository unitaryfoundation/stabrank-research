---
id: S48260
aliases: [S48260]
kind: computation
title: "A mask sum at b = 0.387594 with two populations and a switch"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: []
assumes: []
concludes: []
related: [S48257, S48259]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/SIGNED.md, attacks/auto-S48242-recursive-qubits/bernstein.py, attacks/auto-S48242-recursive-qubits/restricted_masks.py, attacks/auto-S48242-recursive-qubits/restricted_derivative.py, attacks/auto-S48242-recursive-qubits/FORTY.md]
referees: []
superseded_by:
tags: [upper-bound, interpolation, certificate]
statement_sha: a2ecf0bf0ebc710f
---

## Statement

For $`m=10^9\ell`$, $`U=(10^9-1100)\ell`$, $b=0.387594$ and $`p_F=0.367514723`$ the rows in FORTY.md satisfy $`\mathbb E\sum_{|y|\ge1000\ell}2^{-b f_P(y)-(b-p_F)f_F(y)}\le\operatorname{poly}(m)\exp(-10^{-13}m)`$. Here $`\ell`$ is any positive multiple of six.

## Description

The ordinary slots of a face row can now be sampled entirely from either population. Degree-200 Bernstein coefficients bound the second derivatives in the split variable.

## Evidence

FORTY.md Sections 3–5. The rational curvature check leaves at least 19% of each entropy contribution. The Taylor test used 862 intervals and the first derivative test used 16,772.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
