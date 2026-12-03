---
id: S45063
aliases: [S45063]
kind: theorem
title: reduction - a positive answer to IN-FID-2L (S45061) with constants A, C gives TBF (S45060) with constants 2^C A, C
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S44540-two-lagrangian-in-span
uses: [S0001]
assumes: [S45061]
concludes: [S45060]
related: [S45062, S44540]
proofs: [attacks/auto-S44540-two-lagrangian-in-span/README.md#01-reduction]
referees: [attacks/auto-S44540-two-lagrangian-in-span/referees.md#03-referee-s45063]
superseded_by:
tags: [conditioning, stabilizer-geometry, reduction]
lean:
statement_sha: a3b7694ae2db5f15
---

## Statement

If [[S45061]] has a positive answer with constants $(A,C)$, then [[S45060]] has a positive answer with constants $(2^CA,C)$.

## Description

**Proof** (`attacks/auto-S44540-two-lagrangian-in-span/README.md#01-reduction`). The states $|x\rangle$, $x\in S$, all have the $Z$-type Lagrangian and the states $H^{\otimes d}|y\rangle$, $y\in T$, all have the $X$-type Lagrangian. So they form a list of $k=|S|+|T|\le2^{d+1}$ states with at most two Lagrangians and span $V_{S,T}$. [[S45061]] gives fidelity at least $A^{-1}k^{-C}\ge A^{-1}2^{-C(d+1)}$.

With S45062, TBF and IN-FID-2L are the same question up to constants.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent E (claim S44540, PR 157); awaiting a referee.
- 2026-12-03 fresh-context referee `03-referee-S45063`: Correct, with no required fixes. It checked the two Lagrangians, that the list spans exactly $V_{S,T}$, the empty case and $k\le2^{d+1}$. Status set to refereed.
