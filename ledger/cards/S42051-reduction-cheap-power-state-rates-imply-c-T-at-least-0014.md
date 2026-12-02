---
id: S42051
aliases: [S42051]
kind: theorem
title: Q RATES (S42050) implies c_T >= 0.014
status: proved
priority: normal
date: 2026-12-02
round: attacks/auto-S42161-vandermonde-heights
uses: [S42047]
assumes: [S42050]
concludes: [S41810]
related: [S42049, S42164]
proofs: [attacks/auto-S42161-vandermonde-heights/01-vandermonde-heights.md]
referees: []
superseded_by:
tags: [T-state, exponent, reduction]
lean:
statement_sha: 53f107e23a9df9ce
---

## Statement

If the answer to [[S42050]] is yes, then $c_T\ge0.014$, so [[S41810]] holds.

## Description

Immediate from [[S42047]] with $c=0.014$ and the $\lambda$, $\delta_\lambda$ of [[S42050]]. [[S42049]] shows that a yes needs hundreds of $\lambda$ of amortised rate between $1$ and $1.6415$.

## Evidence

`attacks/auto-S42161-vandermonde-heights/01-vandermonde-heights.md`, Theorem 1.3.

## History

- 2026-12-02 created by agent A (claim PR #49, ids S42047-S42079).
