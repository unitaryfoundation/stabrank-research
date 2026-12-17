---
id: S48154
aliases: [S48154]
kind: computation
title: "Six-letter expansions with 26 words in the face dictionary"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S47962-cat-contraction
uses: [S47985, S47986, S48152]
assumes: []
concludes: []
related: [S48153, S48155]
proofs: [attacks/auto-S47962-cat-contraction/FACE_26.md, attacks/auto-S47962-cat-contraction/seven/run.sh, attacks/auto-S47962-cat-contraction/seven/small.py, attacks/auto-S47962-cat-contraction/seven/common.py, attacks/auto-S47962-cat-contraction/seven/screen.cpp, attacks/auto-S47962-cat-contraction/seven/four.py, attacks/auto-S47962-cat-contraction/seven/lift.py, attacks/auto-S47962-cat-contraction/seven/classes.cpp, attacks/auto-S47962-cat-contraction/seven/finish.py, attacks/auto-S47962-cat-contraction/verify_face.py, attacks/auto-S47962-cat-contraction/verify_25.py]
referees: []
superseded_by:
tags: [face-centre, word-dictionary, classification, small-cases]
statement_sha: 8f9be16e4184fe72
---

## Statement

Under the symmetries of [[S47985]] there are 5,397 independent classes of 26-word expansions at length six, with every coefficient nonzero. The largest total score as in [[S48152]] is $-12$. On a dependent support of 26 distinct words the largest score is $-15$.

## Description

The calculation first enumerates 5,069 independent eleven-word classes at length four and 35,520 independent seventeen-word classes at length five. In the six-letter reconstruction a contraction may have one extra term. When one free coefficient remains, a line of possible targets has a dictionary word as its direction. Testing two distinct points on that line suffices to enumerate the candidate supports.

## Evidence

See Sections 1 and 3–5 of FACE_26.md and run `bash seven/run.sh 3` in the attack directory. The proof uses integer and rational calculations. The three- and four-letter support routines work over both components of the coefficients in the basis $1,z$.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
