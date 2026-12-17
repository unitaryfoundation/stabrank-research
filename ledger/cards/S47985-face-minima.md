---
id: S47985
aliases: [S47985]
kind: computation
title: "Exact word counts 2, 3, 6, 9, 15 and 24 for one through six pairs of face states"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S3600, S3603, S4315]
assumes: []
concludes: []
related: [S3613, S47978, S47983]
proofs: [attacks/auto-S47962-cat-contraction/FACE_RANK.md, attacks/auto-S47962-cat-contraction/verify_face.py]
referees: []
superseded_by:
tags: [face-centre, word-dictionary, lower-bound, small-cases]
statement_sha: 28e6691a34df2a54
---

## Statement

In the three-letter face-state dictionary of [[S4315]] the first six word ranks are $(2,3,6,9,15,24)$. Up to slot permutations, cyclic shifts in individual slots and simultaneous reflection with conjugation, the 15-word minimum at length five is unique. These lower bounds concern word rank only.

## Description

Kill one letter group by contraction. A pair of minimum expansions one length down must have many common words with prescribed coefficient ratio. At length five a sign count reduces the check to nine orbits of ten-word expansions. At length six two 15-word expansions can match on at most six words.

## Evidence

FACE_RANK.md, Sections 1–4. The verifier solves the membership equations by integer elimination. It checks both orientations of the fixed expansion in the matching test.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
