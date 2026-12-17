---
id: S48122
aliases: [S48122]
kind: lemma
title: "A general correction on a masked path retains the endpoint discount"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47962-cat-contraction
uses: [S48001, S47993, S47969]
assumes: []
concludes: []
related: [S47989]
proofs: [attacks/auto-S47962-cat-contraction/README.md, attacks/auto-S47962-cat-contraction/verify_pairs730.py, attacks/auto-S47962-cat-contraction/pairs730.json, attacks/auto-S47962-cat-contraction/OPEN.md, attacks/auto-S47962-cat-contraction/verify_quadratic.py]
referees: []
superseded_by:
tags: [upper-bound, magic-cat]
statement_sha: 343d9f409f82504c
---

## Statement

In the normalized price of [[S48001]], a path correction in a general direction with $j\ge1$ unmasked sites and alternating surviving signs costs at most $q P_j-q(1-1/r)P_{j-1}$. This applies even when an end of the path is masked.

## Description

Each replacement by $4A$ passes a fixed bit to the next port. The $j$ remaining steps use the two-state branch recurrence. When the projected bit is fixed, put its phase on the existing control.

## Evidence

Section 28 and fixed_masks() in verify_pairs730.py.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
