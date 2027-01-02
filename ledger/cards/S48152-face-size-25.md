---
id: S48152
aliases: [S48152]
kind: computation
title: "The 54 classes one above the six-letter minimum"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S47962-cat-contraction
uses: [S47985, S47986]
assumes: []
concludes: []
related: [S47987, S48153]
proofs: [attacks/auto-S47962-cat-contraction/FACE_25.md, attacks/auto-S47962-cat-contraction/verify_25.py, attacks/auto-S47962-cat-contraction/verify_face.py]
referees: []
superseded_by:
tags: [face-centre, word-dictionary, classification, small-cases]
statement_sha: bf9c8bad18d982a3
---

## Statement

In the dictionary and under the symmetries of [[S47985]] there are 54 classes of independent 25-word expansions at length six with all coefficients nonzero. Twenty classes have total score $-18$ and 34 have score $-15$, where a coefficient in $`\{1,z^2,z^4\}`$ scores $1$, its negative scores $-1$ and other coefficients score zero.

## Description

Split the 44 five-letter classes of sizes 15 and 16. A contraction lower bound leaves 697 of 1,566,136 splits. A second test either excludes the split or identifies a contraction attaining its lower bound for every feasible digit-count triple. Recursing on those contractions gives 1,558 solutions before symmetries. The 54 classes are closed under pivots.

## Evidence

FACE_25.md and verify_25.py. The verifier regenerates all inputs and checks membership and independence over the rationals in the two coordinates of $1,z$.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
