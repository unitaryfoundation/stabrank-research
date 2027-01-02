---
id: S47992
aliases: [S47992]
kind: theorem
title: "Exact T exponent below 0.394567248626 using the new control price"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47991, S47989, S47988]
assumes: []
concludes: []
related: [S47984, S47982]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify_nested.py]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: 4618fe653638d79d
---

## Statement

The exact stabilizer rank exponent of T is strictly less than $0.394567248626$.

## Description

Price each arbitrary single-qubit input at $1.31506809$. The 43 outer pairs and 454 inner pairs save $2330740711$ units of $3^{48}/10^{12}$. Applying the endpoint phase identity to the same designated terms gives the new root bound.

## Evidence

Sections 20, 21 and 22.3. The verifier checks the existing integer data with the updated price, rounds the savings down and encloses the logarithm of the root between $0.3945672486258$ and $0.3945672486259$.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
