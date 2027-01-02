---
id: S48249
aliases: [S48249]
kind: theorem
title: "Disjoint directed cycles give c_F below 0.36838627770"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S48242-recursive-qubits
uses: [S3611, S3600, S48248]
assumes: []
concludes: []
related: [S4315, S48242]
proofs: [attacks/auto-S48242-recursive-qubits/CYCLES.md, attacks/auto-S48242-recursive-qubits/cycles.py, attacks/auto-S48242-recursive-qubits/cycle_masks.py, attacks/auto-S48242-recursive-qubits/check_graphs.py]
referees: []
superseded_by:
tags: [upper-bound, face-state, stabilizer-rank]
statement_sha: 77d0e1689ec00108
---

## Statement

For $p$ a positive multiple of 71 and $D=38p/71$, a product of $12p+8D$ copies of the face state has a decomposition with at most $`(p+1)^4(2p+1)^2 21^p 8^D`$ stabilizer terms. Thus $`c_F\le(71\log_2 21+114)/1156<0.36838627770`$.

## Description

Pair trivalent vertices using a fixed shift. Match the remaining ports randomly and subdivide a fraction of one matching. The local split cancels every nonempty orientation. Coefficient bounds then control the expected list size.

## Evidence

Sections 2 to 5 of CYCLES.md and the exact pair counts in cycles.py. The logarithmic comparison is certified in cycle_masks.py. The small graph tests supplement the proof.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
