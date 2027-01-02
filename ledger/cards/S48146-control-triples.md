---
id: S48146
aliases: [S48146]
kind: lemma
title: "Three collinear corrections have a common factor"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48140, S48137]
assumes: []
concludes: []
related: [S48143]
proofs: [attacks/auto-S47962-cat-contraction/CONTROLS.md, attacks/auto-S47962-cat-contraction/verify_controls.py, attacks/auto-S47962-cat-contraction/OFFSETS.md, attacks/auto-S47962-cat-contraction/verify_offsets.py]
referees: []
superseded_by:
tags: [exact, cat, upper]
statement_sha: 56aeecf338b75d2d
---

## Statement

On two separately projected paths, suppose the three completions of a fixed prefix have nonzero correction directions $af,bf,cf$ on the other path. If $L$ is the common price allowance for those corrections and $\eta$ is a fractional last-site saving for $(a,b,c)$, the three terms together cost at most $3L(1-\eta)$.

## Description

The correction is real-linear in its direction. After taking the common factor outside, the three last letters have weights $2a,\alpha b,\bar\alpha c$. Apply the projection before the join to the fixed prefix and use multiplicativity.

## Evidence

Section 37.1 gives the directions $(24,0),(28,0),(28,0)$ on 289689600 prefixes and the remaining ratio $(6,7,7)$.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
