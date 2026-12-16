---
id: S48126
aliases: [S48126]
kind: proposition
title: "Four mask lists give an exact T exponent below 0.394556772404"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48124, S48125, S48001, S47997]
assumes: []
concludes: []
related: [S48122, S48123]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify_nested.py, attacks/auto-S47962-cat-contraction/verify_open.py, attacks/auto-S47962-cat-contraction/verify_quadratic.py, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/verify_directions.py, attacks/auto-S47962-cat-contraction/directions.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 02c894a2eebbe488
---

## Statement

The exact complex stabilizer rank exponent of $T^{\otimes n}$ satisfies $c_T<0.394556772404$.

## Description

Use 142 masks on four labels outside the 730 product identities. On the first two labels the new lists replace the lists in [[S48123]]. Use the bound of [[S48124]] for the single-qubit control.

## Evidence

Section 29 gives the rational price, the overlap sums and the final logarithm comparison. The verifier checks the product inequalities again with the new control price and cutoff.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
