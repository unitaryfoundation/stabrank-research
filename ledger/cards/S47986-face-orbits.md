---
id: S47986
aliases: [S47986]
kind: computation
title: "Three minimum six-letter face orbits and their common 18-word orthogonal array"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47962-cat-contraction
uses: [S3600, S4315, S47985]
assumes: []
concludes: []
related: [S47983, S47987]
proofs: [attacks/auto-S47962-cat-contraction/FACE_RANK.md, attacks/auto-S47962-cat-contraction/verify_face.py]
referees: []
superseded_by:
tags: [face-centre, word-dictionary, small-cases, classification]
statement_sha: 7c3149eee35123e9
---

## Statement

In the notation and symmetry group of [[S47985]] there are 43 orbits of independent 16-word solutions at length five with all coefficients nonzero, and three orbits of minimum 24-word solutions at length six. With letters $a,b,-c$ and $z=e^{i\pi/3}$, each 24-word solution has 18 coefficients in $\{-1,-z^2,-z^4\}$ and none in $\{1,z^2,z^4\}$. On these 18 words every ordered letter pair occurs twice in each pair of slots.

## Description

Enumerate the possible 16-word solutions by splitting length-four supports. Contract the remaining target in each slot. Bounds on these contractions leave 1812 cases, each admitting a contraction with a known minimum of at most four words for every feasible triple of counts. The full list at length five now suffices for all three group-size patterns at length six.

## Evidence

FACE_RANK.md, Sections 5–6. The verifier checks all branches, including pivots on repeated tails. It tests the coefficient and orthogonal-array assertions on each orbit.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
