---
id: S47987
aliases: [S47987]
kind: theorem
title: "At least 38 words for seven pairs in the face-state dictionary"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S3600, S3603, S4315, S47985, S47986]
assumes: []
concludes: []
related: [S47983]
proofs: [attacks/auto-S47962-cat-contraction/FACE_RANK.md, attacks/auto-S47962-cat-contraction/verify_face.py]
referees: []
superseded_by:
tags: [face-centre, word-dictionary, lower-bound, small-cases]
statement_sha: f11488ddf38e7ced
---

## Statement

For the three-letter face-state dictionary of [[S4315]] we have $R_7\ge38$. This gives no lower bound on unrestricted stabilizer rank.

## Description

With at most 37 words, cycle a most frequent letter in each slot to $b$. Every contraction killing $b$ gives a minimum 24-word expansion. By [[S47986]] the first contraction has a negative unit term with letters $a,-c$ in positions two and three of the original word. The original coefficient is a unit. Contractions in the latter two positions retain it with opposite signs, so one has a forbidden positive unit.

## Evidence

FACE_RANK.md, Section 7. The only computation needed after the six-letter classification is the two-slot count in [[S47986]].

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
