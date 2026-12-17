---
id: S48083
aliases: [S48083]
kind: theorem
title: "Every CONF witness forces FULL at every spectral point"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S46744-shared-label
uses: [S48082, S43147, S46742]
assumes: [S43146]
concludes: [S46743]
related: [S43148, S46744]
proofs: [attacks/auto-S46744-shared-label/README.md, attacks/auto-S46744-shared-label/verify.py]
referees: []
superseded_by:
tags: [T-state, lower-bound, exponent, asymptotic-spectrum, tensor, matrix-multiplication, reduction]
statement_sha: 16f17cb96cc780d6
---

## Statement

A positive answer to [[S43146]] implies a positive answer to [[S46743]]. In detail, a CONF witness would give
$$2\log_2\phi(L_T)\ge d_\phi(A,B)+d_\phi(A,C)+\tfrac{91}{32}d_\phi(B,C)$$
at every three-party spectral point.

## Description

Apply [[S48082]] to the witness at block length $2P$, and use monotonicity under degeneration as in [[S43147]]. The upper bound $\log_2|S|\le Q+37P/32$ cancels $Q$ and leaves $4-37/32=91/32$ as in [[S46742]]. The converse remains open.

## Evidence

See the proof in Section 1, immediately after the proof of CUT.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
