---
id: S43023
aliases: [S43023]
kind: theorem
title: reduction - a positive answer to FID_poly (S43021) gives S42221 with degree 4C
status: refereed
priority: high
date: 2026-12-02
round: attacks/auto-S42221-inverse-theorem
uses: [S41400]
assumes: [S43021]
concludes: [S42221]
related: [S43022, S42224]
proofs: [attacks/auto-S42221-inverse-theorem/README.md#01-inverse-theorem]
referees: [attacks/auto-S42221-inverse-theorem/referees.md#02-referee]
superseded_by:
tags: [stabilizer-renyi, fidelity, reduction]
lean:
statement_sha: 7450b3b46915fae5
---

## Statement

If $A\ge1$ and $C>0$ satisfy $F_S(|f\rangle)\ge A^{-1}\chi(|f\rangle)^{-C}$ for every $n\ge1$ and every unit $|f\rangle\in(\mathbb C^2)^{\otimes n}$ (a positive answer to [[S43021]]), then $\Psi_2(|f\rangle)\ge A^{-4}\chi(|f\rangle)^{-4C}$ for every $n$ and every unit $|f\rangle$, a positive answer to [[S42221]].

## Description

$\Psi_2\ge F_S^4$ by [[S41400]](4) at $q=2$. This is the step already used inside [[S42224]]; carded so that the equivalence with [[S43022]] is on the graph.

## Evidence

`attacks/auto-S42221-inverse-theorem/README.md#01-inverse-theorem`, Proposition 4.

## History

- 2026-12-02 proved by agent D (claim S42221, PR 97).
- 2026-12-02 refereed Correct by a fresh-context referee (`02-referee.md`).
