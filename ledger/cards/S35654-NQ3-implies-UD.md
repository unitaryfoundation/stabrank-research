---
id: S35654
aliases: [S35654]
kind: theorem
title: reduction - chi(D^n_3) >= c n^2/log n (S35652) implies the face-dimension target UD (S35651) with C = 2/sqrt(c)
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004]
assumes: [S35652]
concludes: [S35651]
related: [S35653]
proofs: [attacks/round53-pg/13-giant-web-adversary.md]
referees: []
superseded_by: S35610
tags: [Dicke, third-layer, dimension, reduction]
lean:
statement_sha: e1c0e4f44268e4d9
---

## Statement

If [[S35652]] holds with constant $c$, then [[S35651]] holds with $C=2/\sqrt c$ (for all large $n$).

## Description

Every decomposition has $K\ge\chi(D^n_3)\ge cn^2/\log_2n$, so $K\log_2K\ge\frac{cn^2}{\log_2n}\log_2\frac{cn^2}{\log_2n}\ge cn^2$ once $cn\ge\log_2n$, hence $C\sqrt{K\log_2K}\ge2n$ exceeds every support dimension. With [[S35653]]: UD is equivalent to the near-quadratic third layer.

## Evidence

`attacks/round53-pg/13-giant-web-adversary.md`, Section 1.1 (Theorem 1.2(b)).

## History

- 2026-11-22 created in round 53 by line 13.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S35610 (referee).
