---
id: S48145
aliases: [S48145]
kind: proposition
title: "Using both paths gives an exact T exponent below 0.394553768798"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48144, S48142, S48136]
assumes: []
concludes: []
related: [S48143]
proofs: [attacks/auto-S47962-cat-contraction/BOTH.md, attacks/auto-S47962-cat-contraction/verify_both.py, attacks/auto-S47962-cat-contraction/verify_offsets.py, attacks/auto-S47962-cat-contraction/OFFSETS.md, attacks/auto-S47962-cat-contraction/both.json, attacks/auto-S47962-cat-contraction/offsets.json, attacks/auto-S47962-cat-contraction/verify_last.py, attacks/auto-S47962-cat-contraction/verify_cross.py, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/prefix.json, attacks/auto-S47962-cat-contraction/directions.json, attacks/auto-S47962-cat-contraction/balance.json, attacks/auto-S47962-cat-contraction/cross.json, attacks/auto-S47962-cat-contraction/verify_quadratic.py]
referees: []
superseded_by:
tags: [exact, cat, upper]
statement_sha: 87c4c60e8b70d67c
---

## Statement

The exact complex stabilizer rank exponent of $T^{\otimes n}$ satisfies $c_T<0.394553768798$.

## Description

Apply the factorization test to the ordinary grids. On clean blocks use the larger of the two savings for earlier groups. Keep the same masked rows and protected columns as in [[S48142]].

## Evidence

BOTH.md, Section 4 and verify_both.py check 730 product inequalities involving 498 states. In units of $3^{48}/10^{12}$ the certificate proves a saving of at least 2659075000 there. Both logarithms in the final estimate give the stated strict upper bound.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
