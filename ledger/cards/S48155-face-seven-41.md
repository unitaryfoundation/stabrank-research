---
id: S48155
aliases: [S48155]
kind: theorem
title: "Seven and eight face pairs need at least 41 and 62 product words"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S47962-cat-contraction
uses: [S47985, S47986, S48152, S48153, S48154]
assumes: []
concludes: []
related: [S4315]
proofs: [attacks/auto-S47962-cat-contraction/FACE_26.md, attacks/auto-S47962-cat-contraction/seven/run.sh, attacks/auto-S47962-cat-contraction/seven/small.py, attacks/auto-S47962-cat-contraction/seven/common.py, attacks/auto-S47962-cat-contraction/seven/screen.cpp, attacks/auto-S47962-cat-contraction/seven/four.py, attacks/auto-S47962-cat-contraction/seven/lift.py, attacks/auto-S47962-cat-contraction/seven/classes.cpp, attacks/auto-S47962-cat-contraction/seven/finish.py, attacks/auto-S47962-cat-contraction/verify_face.py, attacks/auto-S47962-cat-contraction/verify_25.py]
referees: []
superseded_by:
tags: [face-centre, word-dictionary, lower-bound, small-cases]
statement_sha: fcd7955e42cc33de
---

## Statement

In Bevins’s dictionary of product words in $a,b,-a-b$, $`R_7\ge 41`$ and $`R_8\ge 62`$ with arbitrary complex coefficients. These are bounds for this fixed dictionary only.

## Description

Choose a shortest expansion maximizing the sum of the seven largest digit counts, one in each position. In each position contract by killing a most frequent digit. A pivot shows that the surviving tails are distinct. Up to size 40 each contraction has at most 26 terms. Give every original term contributions that sum to zero over the contractions it survives. The six-letter classification implies that each contraction individually has positive total contribution. This contradiction gives the first bound. The second follows from $`2R_8\ge3R_7`$.

## Evidence

Sections 1 and 2 of FACE_26.md give the argument. The verifier checks 57 independent supports of size 24 or 25, 5,397 independent supports of size 26 and 435 score patterns on dependent supports, up to symmetry. For each representative it tests all 729 shifts. The smallest lower bound on the contribution of a contraction is $2/420$.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
