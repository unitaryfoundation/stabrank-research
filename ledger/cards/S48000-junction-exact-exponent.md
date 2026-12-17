---
id: S48000
aliases: [S48000]
kind: proposition
title: "Projecting at the join gives exact T exponent below 0.394562728796"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47999, S47997, S47993]
assumes: []
concludes: []
related: [S47998, S47989]
proofs: [attacks/auto-S47962-cat-contraction/JUNCTION.md, attacks/auto-S47962-cat-contraction/verify_junction.py, attacks/auto-S47962-cat-contraction/verify_quadratic.py, attacks/auto-S47962-cat-contraction/quadratic.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 2d52e2c92c81e96d
---

## Statement

The exact complex stabilizer rank exponent of $T^{\otimes n}$ is strictly less than $0.394562728796$.

## Description

Place the projected bit on the site of the join. The 797 product identities in [[S47998]] admit a direct saving from [[S47999]] and a revised product saving of at least $2407932000\cdot 3^{48}/10^{12}$. The latter replaces the product saving in [[S47998]]. The two additional mask groups remain disjoint.

## Evidence

JUNCTION.md Section 4. The verifier checks the product inequalities, the revised cost and the logarithm of the root by integer and rational arithmetic.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
