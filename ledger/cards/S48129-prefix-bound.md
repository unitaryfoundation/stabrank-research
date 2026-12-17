---
id: S48129
aliases: [S48129]
kind: proposition
title: "Fixed prefixes give an exact T exponent below 0.394555972143"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48124, S48125, S48127, S47997, S48001]
assumes: []
concludes: []
related: [S48126, S48128]
proofs: [attacks/auto-S47962-cat-contraction/PREFIX.md, attacks/auto-S47962-cat-contraction/verify_prefix.py, attacks/auto-S47962-cat-contraction/prefix.json, attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/verify_quadratic.py, attacks/auto-S47962-cat-contraction/verify_directions.py, attacks/auto-S47962-cat-contraction/directions.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: c7b9b1e6034ea01a
---

## Statement

The exact complex stabilizer rank exponent of $T^{\otimes n}$ satisfies $c_T<0.394555972143$.

## Description

Use the fixed prefixes in 352 starting estimates, 295 product inequalities and 30 roots outside the products. Keep the four mask lists of [[S48126]] on separate roots. The new saving on the 730 products replaces the preceding saving.

## Evidence

Section 4 of PREFIX.md gives the rational bound and the logarithm comparison. The verifier counts all overlaps and checks all 190 multiplier tests in prefix.json.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
