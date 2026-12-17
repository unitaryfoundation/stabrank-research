---
id: S48148
aliases: [S48148]
kind: proposition
title: "Grouping corrections gives an exact T exponent below 0.394553725728"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48145, S48146, S48147]
assumes: []
concludes: []
related: [S48136]
proofs: [attacks/auto-S47962-cat-contraction/CONTROLS.md, attacks/auto-S47962-cat-contraction/verify_controls.py, attacks/auto-S47962-cat-contraction/controls.json, attacks/auto-S47962-cat-contraction/verify_cross.py, attacks/auto-S47962-cat-contraction/verify_balance.py, attacks/auto-S47962-cat-contraction/verify_prefix.py, attacks/auto-S47962-cat-contraction/BOTH.md, attacks/auto-S47962-cat-contraction/verify_both.py, attacks/auto-S47962-cat-contraction/verify_offsets.py, attacks/auto-S47962-cat-contraction/OFFSETS.md, attacks/auto-S47962-cat-contraction/both.json, attacks/auto-S47962-cat-contraction/offsets.json, attacks/auto-S47962-cat-contraction/verify_last.py, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/prefix.json, attacks/auto-S47962-cat-contraction/directions.json, attacks/auto-S47962-cat-contraction/balance.json, attacks/auto-S47962-cat-contraction/cross.json, attacks/auto-S47962-cat-contraction/verify_quadratic.py]
referees: []
superseded_by:
tags: [exact, cat, upper]
statement_sha: 2d0d09bcdfc25365
---

## Statement

The exact complex stabilizer rank exponent of $T^{\otimes n}$ satisfies $c_T<0.394553725728$.

## Description

Take $r=1.31453608$ in the normalized projection price. Recompute the earlier charges and retain $19999/20000$ of each discount from Section 35. Group corrections with a common direction and change 356 control lists. The resulting multiplier tests certify a saving of at least $0.0026616775\cdot3^{48}$ inside the products.

## Evidence

Section 37.3 and the rational checks in verify_controls.py bound the remaining cost by $0.79891575002158\cdot3^{48}$ and check both cases of the projection denominator.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
