---
id: S45623
aliases: [S45623]
kind: theorem
title: reduction - BWX (S45100) with constants (A, C) implies BWX_flat (S45620) with the same constants
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S45620-flat-barnes-wall-vectors
uses: []
assumes: [S45100]
concludes: [S45620]
related: [S45622]
proofs: [attacks/auto-S45620-flat-barnes-wall-vectors/README.md#02-reduction]
referees: [attacks/auto-S45620-flat-barnes-wall-vectors/referees.md#05-referee-s45623]
superseded_by:
tags: [reduction, lattice]
lean:
statement_sha: 0e5ba9e0dbabfa51
---

## Statement

If [[S45100]] (BWX) holds with constants $(A,C)$, then [[S45620]] (BWX_flat) holds with constants $(A,C)$.

## Description

Immediate: flat vectors are nonzero vectors of $L_n$ (`README.md#02-reduction`, Proposition 3). With [[S45622]], BWX and BWX_flat are the same conjecture up to the constants.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S45620, run 56).
- 2026-12-03 refereed by a fresh-context referee (`05-referee-S45623.md`): Correct, no required fixes. Status refereed.
