---
id: S48182
aliases: [S48182]
kind: proposition
title: "Ceilings for the separate prices of arbitrary rectangles on three to ten qubits"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S46744-shared-label
uses: [S41561, S43100, S48180]
assumes: []
concludes: []
related: [S43147, S48093]
proofs: [attacks/auto-S46744-shared-label/RECTANGLES.md, attacks/auto-S46744-shared-label/verify_rectangles.py, attacks/auto-S46744-shared-label/audit_rectangles.py, attacks/auto-S46744-shared-label/SMALL.md, attacks/auto-S46744-shared-label/ASYMMETRIC.md]
referees: []
superseded_by:
tags: [tensor, matrix-multiplication, degeneration, lower-bound]
statement_sha: dcbab1728362a16b
---

## Statement

Assume the general rectangular exponent upper bound of Amanov, van den Berg and Zuiddam. For a degeneration as in [[S48180]] on $b$ first qubits with $3\le b\le10$, and a complex spectral point with $t=d(B,C)>0$, $v=d(A,B)$, $u=d(A,C)$, we have $(\sum n_{pq}p^{v/t}q^{u/t})^t\le 2^{bc_b}2^{b(1-t)}k^t$. The eight values of $10^9 c_b$ in order are 69463482, 75745710, 80744194, 86371230, 91012570, 94824762, 97641360 and 100087305. At $t=0$ the maximum of the individual prices suffices.

## Description

The proof permits different wire prices, partial pieces and any number of entangled source columns. It bounds the certificate with separate prices, leaving room for stronger estimates of the spectral value.

## Evidence

RECTANGLES.md, Sections 1, 3 and 4. The integer verifier tests 236,196 shapes at grid points and 136 intervals. A separate numerical audit uses supporting lines on a different grid.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
