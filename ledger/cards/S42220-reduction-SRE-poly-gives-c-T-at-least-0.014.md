---
id: S42220
aliases: [S42220]
kind: theorem
title: reduction - a polynomial lower bound on the stabilizer Renyi moment Psi_q gives chi(T^n) >= 2^(lambda_q n / C); SRE_poly (S42219) gives the exact goal S41810
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S42219-sre-polynomial
uses: [S0001, S41400]
assumes: [S42219]
concludes: [S41810]
related: [S42122, S42123, S41167, S41401]
proofs: [attacks/auto-S42219-sre-polynomial/README.md#01-reduction]
referees: [attacks/auto-S42219-sre-polynomial/referees.md#02-referee-s42220-a, attacks/auto-S42219-sre-polynomial/referees.md#03-referee-s42220-b]
superseded_by:
tags: [stabilizer-renyi, T-state, exponent, reduction]
lean:
statement_sha: 4ffded9b3e5ed788
---

## Statement

1. Let $q>1$, $A\ge1$ and $C>0$, and suppose $\Psi_q(|f\rangle)\ge A^{-1}\chi(|f\rangle)^{-C}$ for every $n\ge1$ and every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$, with $\Psi_q$ as in [[S41400]]. Then $\chi(|T\rangle^{\otimes n})\ge2^{\lambda_qn/C}$ for every $n\ge1$, where $\lambda_q=-\log_2(\frac12+2^{-q})$.
2. Assume [[S42219]]. Then $\chi(|T\rangle^{\otimes n})\ge2^{7n/500}$ for every integer $n\ge1$.

## Description

Part 1: $\Psi_q(T^{\otimes N})=2^{-\lambda_qN}$ by multiplicativity and $\Psi_q(T)=\frac12+2^{-q}$ ([[S41400]](1)), so the hypothesis gives $\chi(T^{\otimes N})\ge A^{-1/C}2^{\lambda_qN/C}$. Submultiplicativity of $\chi$ under tensor products removes $A$, as in [[S42123]]. Part 2 is part 1 at $q=2$, $C=29$: $\lambda_2/29=\log_2(4/3)/29=0.014311\ldots\ge0.014$.

Thresholds: any $C\le29.64$ at $q=2$ and any $C\le59.29$ at $q=4$ give [[S41810]]. Part 1 is the polynomial counterpart of [[S41167]], which takes the subexponential hypothesis [[S41166]] to a superpolynomial exact bound.

## Evidence

`attacks/auto-S42219-sre-polynomial/README.md#01-reduction`, Theorem A and Corollary B.

## History

- 2026-12-02 proved by agent E (claim S42219, PR 78).
- 2026-12-02 refereed Correct by a fresh-context referee (`02-referee-s42220-a.md`).
- 2026-12-02 second independent referee Correct (`03-referee-s42220-b.md`); both noted that part 1 uses the hypothesis only on $T$-powers, and that $A>0$ suffices.
