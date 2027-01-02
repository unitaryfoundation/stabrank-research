---
id: S48123
aliases: [S48123]
kind: proposition
title: "Projected masked paths and 730 product inequalities give exact T exponent below 0.394556967152"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48122, S47997, S48001]
assumes: []
concludes: []
related: [S47998]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify_pairs730.py, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/OPEN.md, attacks/auto-S47962-cat-contraction/verify_quadratic.py]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 86164f3a19b6a5cb
---

## Statement

The exact complex stabilizer rank exponent of $T^{\otimes n}$ satisfies $c_T<0.394556967152$.

## Description

Use the 37 general directions with the extra saving in [[S48122]]. Choose the product rows and multipliers with the single-path discount included. No product row draws on either masked label.

## Evidence

Section 28. The certificate uses 730 product identities, 169 auxiliary tests and one final test. The verifier reconstructs all rows and checks the final price and logarithm by rational arithmetic.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
