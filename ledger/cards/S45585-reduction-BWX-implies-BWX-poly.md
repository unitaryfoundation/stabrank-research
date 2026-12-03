---
id: S45585
aliases: [S45585]
kind: theorem
title: reduction - BWX (S45100) with constants (A, C) is BWX_poly (S45581) with constants (A, 0, C)
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S45580-bwx-quasi-polynomial
uses: []
assumes: [S45100]
concludes: [S45581]
related: [S45580]
proofs: [attacks/auto-S45580-bwx-quasi-polynomial/README.md#02-corollaries]
referees: [attacks/auto-S45580-bwx-quasi-polynomial/referees.md#06-referee-s45585]
superseded_by:
tags: [reduction, lattice]
lean:
statement_sha: e175d89c7c8d786a
---

## Statement

If [[S45100]] (BWX) holds with constants $(A,C)$, then [[S45581]] (BWX_poly) holds with constants $(A,0,C)$.

## Description

Immediate: $(n+1)^0=1$ (`02-corollaries.md`, Proposition 1(a)). The card records that BWX_poly is the weaker statement.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S45580, PR 170, run 55).
- 2026-12-03 refereed by a fresh-context referee (`06-referee-S45585.md`): Correct. Status refereed.
