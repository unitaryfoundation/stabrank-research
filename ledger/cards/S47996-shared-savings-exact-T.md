---
id: S47996
aliases: [S47996]
kind: proposition
title: "Combining 502 inequalities gives exact T exponent below 0.394566484611"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47995, S47993, S47992]
assumes: []
concludes: []
related: [S47988, S47989]
proofs: [attacks/auto-S47962-cat-contraction/PRICES.md, attacks/auto-S47962-cat-contraction/verify_pool.py, attacks/auto-S47962-cat-contraction/pool.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 1b593a6d460755bd
---

## Statement

The exact stabilizer rank exponent of T powers is strictly below $0.394566484611$.

## Description

Use one multiplicative function attaining the asymptotic rank of T. Pair the 25-site states across groups, including 11 mixed pairs between roots and children. The earlier pairing saving is replaced by $2373408356$ units of $3^{48}/10^{12}$, while the two extra mask groups and the endpoint correction are retained.

## Evidence

Section 3 of PRICES.md. The integer certificate verifiable by verify_pool.py has 502 rows, involving 521 states, with a rounding cost less than 0.067 units.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
