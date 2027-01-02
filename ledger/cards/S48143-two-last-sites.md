---
id: S48143
aliases: [S48143]
kind: lemma
title: "Two final triples can be used together on a rank-one grid"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48140, S48001, S47994]
assumes: []
concludes: []
related: [S48141]
proofs: [attacks/auto-S47962-cat-contraction/BOTH.md, attacks/auto-S47962-cat-contraction/verify_both.py, attacks/auto-S47962-cat-contraction/verify_offsets.py, attacks/auto-S47962-cat-contraction/OFFSETS.md]
referees: []
superseded_by:
tags: [exact, cat, upper]
statement_sha: 712c079808d16a78
---

## Statement

On two separately projected paths, suppose the real multipliers of the nine last-letter coefficients have rank one and are all nonzero. If the savings per letter on rows and columns are $h,v$ in parts per billion as in [[S48140]], the normalized price of all nine terms is at most $9(1-h/10^9)(1-v/10^9)$.

## Description

The two actual prefixes are fixed and the original cat coefficients on the last sites already factor.

## Evidence

Factor the residual multipliers into one column and one row. Prepare the two triples with the same multiplicative assignment, then join the fixed prefixes. See BOTH.md, Section 1.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
