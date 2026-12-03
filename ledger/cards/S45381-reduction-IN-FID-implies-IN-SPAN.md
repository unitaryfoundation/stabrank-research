---
id: S45381
aliases: [S45381]
kind: theorem
title: reduction - a positive answer to IN-FID (S44540) with constants A, C gives IN-SPAN (S43822) with constants A, C+1, through the max-determinant in-span basis
status: refereed
priority: normal
date: 2026-12-03
round: attacks/auto-S44540-max-volume
uses: [S0001, S45380]
assumes: [S44540]
concludes: [S43822]
related: [S44542, S44541, S44543, S43823]
proofs: [attacks/auto-S44540-max-volume/README.md#01-max-volume]
referees: [attacks/auto-S44540-max-volume/referees.md#02-referee-s45380]
superseded_by:
tags: [conditioning, reduction]
lean:
statement_sha: 6fa7a195024912a0
---

## Statement

If [[S44540]] has a positive answer with constants $(A,C)$, then [[S43822]] has a positive answer with constants $(A,C+1)$: every subspace $W$ spanned by $k\ge1$ unit stabilizer states has a basis of unit stabilizer states lying in $W$ whose Gram matrix has least eigenvalue at least $A^{-1}k^{-C-1}$.

## Description

**Proof** (`attacks/auto-S44540-max-volume/README.md#01-max-volume`, Corollary). NORM-BASED. Apply [[S44540]] to the $k$ spanning states: $F(W)\ge A^{-1}k^{-C}$. By [[S45380]](3), the max-determinant basis $B^\star$ from the stabilizer states of $W$ has $\lambda_{\min}(G_{B^\star})\ge F(W)/\dim W\ge A^{-1}k^{-C-1}$, since $\dim W\le k$.

With [[S44542]] (the converse with degree $+1$), IN-FID and IN-SPAN are equivalent up to one degree.

## Evidence

Proof file above.

## History

- 2026-12-03 proved by agent D (claim S44540, PR 165); awaiting a referee.
- 2026-12-03 fresh-context referee `02-referee-S45380` (covering S45380 and S45381): Correct, no required fixes. It checked the quantifiers (dependent or repeated spanning lists, $\dim W\le k$, every $n$, $k=1$) and the constants $(A,C+1)$. Status refereed.
