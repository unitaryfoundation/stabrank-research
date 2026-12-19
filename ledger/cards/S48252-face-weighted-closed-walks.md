---
id: S48252
aliases: [S48252]
kind: theorem
title: "A face exponent below 0.367796 from weighted closed walks"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S3611, S3600, S48248]
assumes: []
concludes: []
related: [S48249]
proofs: [attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py, attacks/auto-S48242-recursive-qubits/WALKS.md, attacks/auto-S48242-recursive-qubits/walks.py]
referees: []
superseded_by:
tags: [upper-bound, face-state, graph]
statement_sha: f8ede04c9c4ac69f
---

## Statement

For every positive integer $N$ there is a stabilizer decomposition of the face state on $284N$ qubits of size $`O((21^{19}8^7)^N)`$. Thus $`c_F\le(19\log_2 21+21)/284<0.367796`$.

## Description

Pair the local identities and connect copies of a 19-pair pattern by independent uniform bijections. Bound each double visit by the sum of two routings. The resulting weighted walks decay exponentially with length. First choose matchings with bounded total walk weight, then choose shifts.

## Evidence

WALKS.md gives the proof. The integer program walks.py checks all transition counts and the contraction of the walk matrix after 4,096 steps. It also checks the final logarithmic inequality using integer powers.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
