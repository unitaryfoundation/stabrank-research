---
id: S4440
aliases: [S4440]
kind: question
title: Q - in an optimal decomposition of a Dicke state, must the relative quadratic part of a large overlap vanish
status: stated
priority: parked
date: 2026-10-31
round: attacks/round38-prove
uses: [S0001, S0041]
assumes: []
concludes: []
related: [S3066, S3902, S3693, S3750]
proofs: []
referees: []
superseded_by:
tags: [question, overlaps, optimal-decomposition]
lean:
statement_sha: 08c1278b005e0bbb
---

## Statement

For an optimal decomposition of $D^n_k$ with $k\in\{3,5,7\}$ and $n\ge2k+2$, and a pair of pieces with $\dim A_{12}\ge6$ whose difference of quadratic forms $\Delta q_{12}$ has rank at least $4$ on $A_{12}$, must $\Delta q_{12}\equiv0$ hold on $A_{12}$?

## Description

S3066 claimed four laws for overlaps of pieces. Laws 1 and 4 fail for general decompositions, no proof there used optimality, and its sources are dead, so round 38 replaced it by the live cards S3902, S3693, S3750, S3903, S3904, S3905. Law 2 has no live card. This question keeps the part that could still be true. No step in the ledger derives a quadratic constraint from minimality, and a refutation would need a known optimal decomposition with a large overlap.

## Evidence

`attacks/round38-prove/P05-report.md`, `attacks/round38-prove/P05-note.md`, `attacks/round38-prove/referee-Q09.md`.

## History

- 2026-10-31 created in round 38 by the coordinator, on referee Q09's advice, when S3066 was deprecated.
- 2026-11-27 parked (ledger cleanup): the exact goal [[S0023]] is settled and no carded reduction leads from this card to the open goals [[S41800]] or [[S41810]]. Unpark by carding such a reduction.
