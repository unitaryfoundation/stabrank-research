---
id: S48132
aliases: [S48132]
kind: proposition
title: "Changing control coefficients gives an exact T exponent below 0.394555465554"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48129, S48130, S48131, S47997]
assumes: []
concludes: []
related: [S48124]
proofs: [attacks/auto-S47962-cat-contraction/BALANCE.md, attacks/auto-S47962-cat-contraction/verify_balance.py, attacks/auto-S47962-cat-contraction/balance.json, attacks/auto-S47962-cat-contraction/PREFIX.md, attacks/auto-S47962-cat-contraction/verify_prefix.py, attacks/auto-S47962-cat-contraction/prefix.json, attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/verify_quadratic.py, attacks/auto-S47962-cat-contraction/verify_directions.py, attacks/auto-S47962-cat-contraction/directions.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: abdfe9a1f6833cd0
---

## Statement

The exact complex stabilizer rank exponent of $T^{\otimes n}$ satisfies $c_T<0.394555465554$.

## Description

Use [[S48130]] in 142 products and adjust the individual directions in 304 products. These changes overlap on 119 products. Retain the distribution of each prefix correction when counting zeros. The joint price inequalities give a saving of at least $2606270000\cdot 3^{48}/10^{12}$ on the paired roots.

## Evidence

BALANCE.md, Sections 3 and 4. The verifier checks the integer coefficients, the 207 multiplier tests and the logarithm of the final rational price.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
