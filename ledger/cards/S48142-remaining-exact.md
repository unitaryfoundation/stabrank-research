---
id: S48142
aliases: [S48142]
kind: proposition
title: "Grouping the surviving words gives an exact T exponent below 0.394553781424"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48136, S48139, S48140, S48141]
assumes: []
concludes: []
related: [S48132, S48134]
proofs: [attacks/auto-S47962-cat-contraction/OFFSETS.md, attacks/auto-S47962-cat-contraction/verify_offsets.py, attacks/auto-S47962-cat-contraction/offsets.json, attacks/auto-S47962-cat-contraction/remaining.json, attacks/auto-S47962-cat-contraction/verify_last.py, attacks/auto-S47962-cat-contraction/verify_cross.py, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/prefix.json, attacks/auto-S47962-cat-contraction/directions.json, attacks/auto-S47962-cat-contraction/balance.json, attacks/auto-S47962-cat-contraction/cross.json, attacks/auto-S47962-cat-contraction/verify_quadratic.py]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 0d9096ce640a79a9
---

## Statement

The exact complex stabilizer rank exponent of $T^{\otimes n}$ satisfies $c_T<0.394553781424$.

## Description

Apply the new triple prices on both paths after counting the effects of the earlier masks. For the 3,557 columns in [[S48136]], use a lower bound on the saving that holds for every available action. Recalculate the 498 state estimates and 730 product inequalities starting with [[S48136]].

## Evidence

OFFSETS.md, Sections 4–5. The verifier checks 204 multiplier tests from remaining.json and compares the price in both cases for the normalizing denominator.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
