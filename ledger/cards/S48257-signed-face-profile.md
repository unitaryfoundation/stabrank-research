---
id: S48257
aliases: [S48257]
kind: computation
title: "Signed face rows in the Boolean recursion at b = 0.38764"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: []
assumes: []
concludes: []
related: [S48253, S48256]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/SIGNED.md, attacks/auto-S48242-recursive-qubits/signed_masks.py, attacks/auto-S48242-recursive-qubits/signed_derivative.py]
referees: []
superseded_by:
tags: [upper-bound, interpolation, certificate]
statement_sha: d200077645557cd0
---

## Statement

For any positive multiple $`\ell`$ of six take $`m=10^9\ell`$, $`U=(10^9-1100)\ell`$, $b=0.38764$ and $`p_F=0.367547`$. With $`f_P,f_F`$ the counts of vanishing multipliers from SIGNED.md, $`\mathbb E\sum_{|y|\ge1000\ell}2^{-b f_P(y)-(b-p_F)f_F(y)}\le\operatorname{poly}(m)\exp(-10^{-13}m)`$.

## Description

A bit from the first group can change the target number of marks in a face row. Sampling the ordinary slots from the entire mask makes each face contribution to the log cost concave in the split variable.

## Evidence

SIGNED.md, signed_masks.py and signed_derivative.py. The Taylor and chain-rule checks used 523 and 6,390 intervals respectively.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
