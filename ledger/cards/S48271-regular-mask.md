---
id: S48271
aliases: [S48271]
kind: computation
title: "Shuffling ordinary face slots gives a mask estimate at 0.386727"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: []
assumes: []
concludes: []
related: [S48269, S48266]
proofs: [attacks/auto-S48242-recursive-qubits/README.md, attacks/auto-S48242-recursive-qubits/REGULAR.md, attacks/auto-S48242-recursive-qubits/regular.py, attacks/auto-S48242-recursive-qubits/regular_der.py]
referees: []
superseded_by:
tags: [upper-bound, interpolation, certificate]
statement_sha: 92b6fcd87f029819
---

## Statement

For $`m=10^9\ell`$, $`U=(10^9-1100)\ell`$, $b=0.386727$ and $`p_F=0.36750482`$ the rows in REGULAR.md satisfy $`\mathbb E\sum_{|u|\ge1000\ell}2^{-b f_P(u)-(b-p_F)f_F(u)}\le\operatorname{poly}(m)\exp(-10^{-15}m)`$ for every positive integer $`\ell`$.

## Description

The four face rows at each star use the three edges of a triangle and the remaining pair on the five leaves. Separate shuffles fix the number of copies of each bit in the ordinary slots, including unused slots.

## Evidence

REGULAR.md. Taylor enclosures on 864 intervals and a second calculation from the 64 assignments and four fixed leaf pairs on 7,954 intervals.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
