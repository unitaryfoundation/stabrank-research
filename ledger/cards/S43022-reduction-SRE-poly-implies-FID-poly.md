---
id: S43022
aliases: [S43022]
kind: theorem
title: reduction - a positive answer to S42221 (Psi_2 polynomial in the rank) gives FID_poly (S43021), degree multiplied by C_0
status: refereed
priority: high
date: 2026-12-02
round: attacks/auto-S42221-inverse-theorem
uses: [S43020]
assumes: [S42221]
concludes: [S43021]
related: [S43023, S42223]
proofs: [attacks/auto-S42221-inverse-theorem/README.md#01-inverse-theorem]
referees: [attacks/auto-S42221-inverse-theorem/referees.md#02-referee]
superseded_by:
tags: [stabilizer-renyi, fidelity, reduction]
lean:
statement_sha: 6dc56527268b2be1
---

## Statement

Let $C_0$ be the absolute constant of [[S43020]](2). If $A\ge1$ and $C>0$ satisfy $\Psi_2(|f\rangle)\ge A^{-1}\chi(|f\rangle)^{-C}$ for every $n\ge1$ and every unit $|f\rangle\in(\mathbb C^2)^{\otimes n}$ (a positive answer to [[S42221]]), then $F_S(|f\rangle)\ge A^{-C_0}\chi(|f\rangle)^{-C_0C}$ for every $n$ and every unit $|f\rangle$, a positive answer to [[S43021]].

## Description

$F_S\ge\Psi_2^{C_0}$ by [[S43020]](2). With [[S43023]] the two questions are equivalent.

## Evidence

`attacks/auto-S42221-inverse-theorem/README.md#01-inverse-theorem`, Proposition 3.

## History

- 2026-12-02 proved by agent D (claim S42221, PR 97).
- 2026-12-02 refereed Correct by a fresh-context referee (`02-referee.md`).
