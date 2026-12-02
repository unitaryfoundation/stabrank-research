---
id: S43024
aliases: [S43024]
kind: theorem
title: reduction - a positive answer to FID_poly (S43021) gives FLR (S42132) with eps = 1 and c = theta/2
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42221-inverse-theorem
uses: [S0001, S0040]
assumes: [S43021]
concludes: [S42132]
related: [S42135, S42133, S43025]
proofs: [attacks/auto-S42221-inverse-theorem/README.md#01-inverse-theorem]
referees: [attacks/auto-S42221-inverse-theorem/referees.md#02-referee]
superseded_by:
tags: [fidelity, reduction]
lean:
statement_sha: 710ad19a8c22fee0
---

## Statement

Let $\theta=\log_2(1/\cos^2\frac\pi8)$. If $A\ge1$ and $C>0$ satisfy $F_S(|f\rangle)\ge A^{-1}\chi(|f\rangle)^{-C}$ for every $n\ge1$ and every unit $|f\rangle\in(\mathbb C^2)^{\otimes n}$ (a positive answer to [[S43021]]), then [[S42132]] holds with $\epsilon=1$ and $c=\theta/2$: for all sufficiently large $n$, every unit $\phi\in(\mathbb C^2)^{\otimes n}$ with $\chi(\phi)\le n^3$ has $F_S(\phi)\ge2^{-\theta n/2}$.

## Description

$F_S(\phi)\ge A^{-1}n^{-3C}\ge2^{-\theta n/2}$ once $\log_2A+3C\log_2n\le\theta n/2$. With [[S43022]], [[S42221]] implies [[S42132]]. Neither adds a chain to a goal, since [[S42132]] has none.

## Evidence

`attacks/auto-S42221-inverse-theorem/README.md#01-inverse-theorem`, Proposition 5.

## History

- 2026-12-02 proved by agent D (claim S42221, PR 97).
- 2026-12-02 refereed Correct by a fresh-context referee (`02-referee.md`); S0040 added to `uses` on its optional remark.
