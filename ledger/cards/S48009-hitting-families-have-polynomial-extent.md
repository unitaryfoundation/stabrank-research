---
id: S48009
aliases: [S48009]
kind: theorem
title: "The uniform state on the complement of c disjoint subcubes has extent at most (c+1)^2.572"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S41673-three-state-capture
uses: [S0001, S2301, S48008]
assumes: []
concludes: []
related: [S45263, S45262, S45261, S45265, S45266, S45267, S46101]
proofs: [attacks/auto-S41673-three-state-capture/README.md, attacks/auto-S41673-three-state-capture/verify.py]
referees: []
superseded_by:
tags: [extent, rank-extent, hitting-family, product-list, NORM-BASED]
statement_sha: ccbdc9cf937e2fc6
---

## Statement

For $c\ge1$ pairwise disjoint subcubes of $\mathbb F_2^n$ with nonempty complement $Z$,
$$
 \xi(|Z|^{-1/2}1_Z)\le(c+1)^{2.572}.
$$
In particular [[S45263]] has a positive answer, uniformly in $n$.

## Description

NORM-BASED. Subtract the subcube indicators from the all-ones vector. Only the letters $|0\rangle,|1\rangle,|+\rangle$ occur up to scalars, so the two-axis bound of [[S48008]] applies.

## Evidence

Section 6.3. Neither a density hypothesis on $Z$ nor a restriction on the fixed sets is used.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
