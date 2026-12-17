---
id: S48153
aliases: [S48153]
kind: theorem
title: "Seven and eight face pairs need at least 39 and 59 product words"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S47962-cat-contraction
uses: [S47985, S47986, S47987, S48152]
assumes: []
concludes: []
related: [S4315]
proofs: [attacks/auto-S47962-cat-contraction/FACE_25.md, attacks/auto-S47962-cat-contraction/verify_25.py, attacks/auto-S47962-cat-contraction/verify_face.py]
referees: []
superseded_by:
tags: [face-centre, word-dictionary, small-cases, lower-bound]
statement_sha: c53d97b0accbdd33
---

## Statement

In Bevins's three-letter dictionary, $`R_7\ge39`$ and $`R_8\ge59`$ over arbitrary complex coefficients. These bounds apply only to the minimum number of product words.

## Description

At 38 words at most two positions can contain a digit of frequency 14 by the two-column argument. Maximize the number of such positions and split at a position of type 13,13,12. This gives two size-25 expansions at length six with twelve common terms whose scores cancel in pairs. Their combined score would have to be at least $-26$, whereas [[S48152]] gives at most $-30$. Summing three contractions gives the bound at length eight.

## Evidence

FACE_25.md. The classification also gives a maximum of six compatible coefficients when word positions are ignored.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
