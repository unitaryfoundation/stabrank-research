---
id: S45586
aliases: [S45586]
kind: theorem
title: reduction - BWX_poly (S45581) with constants (A, C1, C2) implies BWX_qp (S45580) with a = 1 and constant log2 A + C1 + C2 + 1
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S45580-bwx-quasi-polynomial
uses: [S45101]
assumes: [S45581]
concludes: [S45580]
related: [S45100]
proofs: [attacks/auto-S45580-bwx-quasi-polynomial/README.md#02-corollaries]
referees: [attacks/auto-S45580-bwx-quasi-polynomial/referees.md#07-referee-s45586]
superseded_by:
tags: [reduction, lattice]
lean:
statement_sha: 5af42d9b2fc5c8f5
---

## Statement

If [[S45581]] (BWX_poly) holds with constants $(A,C_1,C_2)$, then [[S45580]] (BWX_qp) holds with $a=1$ and constant $A'=\log_2A+C_1+C_2+1$.

## Description

`02-corollaries.md`, Proposition 1(b). Put $\Lambda=\log_2(2(n+1)\|b\|^2)$. Nonzero $b\in L_n$ have $\|b\|\ge1$ ([[S45101]](1)), so $\Lambda\ge1$, $\log_2(n+1)\le\Lambda$ and $\log_2\|b\|^2\le\Lambda$. Hence $\log_2\xi(b)\le\log_2A+(C_1+C_2)\Lambda\le A'\Lambda$.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S45580, PR 170, run 55).
- 2026-12-03 refereed by a fresh-context referee (`07-referee-S45586.md`): Correct. Status refereed.
