---
id: S45622
aliases: [S45622]
kind: theorem
title: reduction - BWX_flat (S45620) with constants (A, C) implies BWX (S45100) with constants ((1 + sqrt A)^2, max(C, 2))
status: refereed
priority: high
date: 2026-12-03
round: attacks/auto-S45620-flat-barnes-wall-vectors
uses: [S45621, S45101]
assumes: [S45620]
concludes: [S45100]
related: [S45102, S45103]
proofs: [attacks/auto-S45620-flat-barnes-wall-vectors/README.md#02-reduction]
referees: [attacks/auto-S45620-flat-barnes-wall-vectors/referees.md#04-referee-s45622]
superseded_by:
tags: [reduction, extent, lattice]
lean:
statement_sha: 149a5d1618914fda
---

## Statement

If [[S45620]] (BWX_flat) holds with constants $(A,C)$, then [[S45100]] (BWX) holds with constants $((1+\sqrt A)^2,\max(C,2))$.

## Description

**Proof** (`README.md#02-reduction`, Proposition 2). For nonzero $b\in L_n$ put $N=\|b\|^2\ge1$ ([[S45101]](1)). The greedy decomposition [[S45621]] gives $\sqrt{\xi(b)}\le N+\sqrt{\xi(r)}$ with $r=0$ or $r$ flat and $\|r\|^2\le N$. So $\sqrt{\xi(b)}\le N+\sqrt AN^{C/2}\le(1+\sqrt A)N^{\max(C,2)/2}$.

With [[S45102]] and [[S45103]], BWX_flat reaches EXT_gamma and S42120.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent B (claim S45620, run 56).
- 2026-12-03 refereed by a fresh-context referee (`04-referee-S45622.md`): Correct, no required fixes. Status refereed.
