---
id: S48151
aliases: [S48151]
kind: theorem
title: "The exact T exponent is below 0.394553642332"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48149, S48150, S48148, S48145]
assumes: []
concludes: []
related: [S48123]
proofs: [attacks/auto-S47962-cat-contraction/MIXED_MASKS.md, attacks/auto-S47962-cat-contraction/verify_mixed_masks.py, attacks/auto-S47962-cat-contraction/verify_controls.py, attacks/auto-S47962-cat-contraction/mixed_masks.json, attacks/auto-S47962-cat-contraction/CONTROLS.md, attacks/auto-S47962-cat-contraction/BOTH.md, attacks/auto-S47962-cat-contraction/verify_both.py, attacks/auto-S47962-cat-contraction/verify_offsets.py, attacks/auto-S47962-cat-contraction/OFFSETS.md, attacks/auto-S47962-cat-contraction/both.json, attacks/auto-S47962-cat-contraction/offsets.json, attacks/auto-S47962-cat-contraction/verify_last.py, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/prefix.json, attacks/auto-S47962-cat-contraction/directions.json, attacks/auto-S47962-cat-contraction/balance.json, attacks/auto-S47962-cat-contraction/cross.json, attacks/auto-S47962-cat-contraction/verify_cross.py, attacks/auto-S47962-cat-contraction/verify_prefix.py, attacks/auto-S47962-cat-contraction/verify_quadratic.py]
referees: []
superseded_by:
tags: [exact, cat, upper]
statement_sha: 3c0bcdd0b532aa38
---

## Statement

The exact stabilizer rank exponent of the qubit $T$ state satisfies
~~~math
  c_T=\lim_{n\to\infty}\frac{\log_2\chi(T^{\otimes n})}{n}<0.394553642332.
~~~

## Description

Use the projections and prices of [[S48148]]. Replace its control changes by the 532 changes of Section 38. The remaining normalized price is at most $0.79890679082733$ times $3^{48}$.

## Evidence

The checker verifies all 730 product inequalities, the 498 reserved states, the histogram counts, the multiplier tests and the two logarithmic bounds. The calculation is exact and does not assume a matrix multiplication result.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
