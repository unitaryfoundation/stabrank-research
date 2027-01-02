---
id: S48130
aliases: [S48130]
kind: lemma
title: "A rank-one update can preserve the entire residual table of a pair of paths"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S47995, S48001, S48127]
assumes: []
concludes: []
related: [S48129]
proofs: [attacks/auto-S47962-cat-contraction/BALANCE.md, attacks/auto-S47962-cat-contraction/verify_balance.py, attacks/auto-S47962-cat-contraction/balance.json, attacks/auto-S47962-cat-contraction/PREFIX.md, attacks/auto-S47962-cat-contraction/verify_prefix.py, attacks/auto-S47962-cat-contraction/prefix.json, attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/verify_quadratic.py, attacks/auto-S47962-cat-contraction/verify_directions.py, attacks/auto-S47962-cat-contraction/directions.json]
referees: []
superseded_by:
tags: [stabilizer-rank, upper-bound, magic-cat]
statement_sha: f821c2dfe6a37f7a
---

## Statement

For labels $w,t$ and control terms $w^{\mathsf T}Mt+L_w\cdot t+R_t\cdot w$, replace $M,L_w,R_t$ by $M+U+V,L_w-U^{\mathsf T}w,R_t-Vt$. Every coefficient is unchanged. If the new matrix has rank at most one, the new bilinear term needs at most one product of directional corrections.

## Description

The two linear changes subtract exactly the two added bilinear forms. Factor a nonzero new matrix as a column times a row. Set aside the old control and residual at each child reserved for a later product before applying this transformation to the rest.

## Evidence

BALANCE.md, Section 2. The verifier checks the determinant for each updated product.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
