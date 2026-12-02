---
id: S42226
aliases: [S42226]
kind: question
title: Q SRE_qp - is the stabilizer Renyi moment quasi-polynomial in the rank, Psi_2(f) >= A^(-1) 2^(-c log2^2 chi(f)) for some c < 1/(8 log2 15)
status: stated
priority: high
date: 2026-12-02
round: attacks/auto-S42226-sre-quasipoly-wte
uses: [S0001, S41400]
related: [S42221, S42080, S41800, S41166, S41401, S41480, S42120]
proofs: []
referees: []
superseded_by:
tags: [stabilizer-renyi, pauli-spectrum, question, open, rank-extent]
lean:
statement_sha: 9a18a873dbb81f8b
---

## Statement

Are there constants $A\ge1$ and $c$ with $0<c<\frac1{8\log_215}$ ($\approx0.0320$) such that every unit vector $|f\rangle\in(\mathbb C^2)^{\otimes n}$, for every $n\ge1$, satisfies
$$\Psi_2(|f\rangle)\ \ge\ A^{-1}\,2^{-c\,(\log_2\chi(|f\rangle))^2},$$
with $\Psi_2$ the second stabilizer Renyi moment of [[S41400]] and $\chi$ the stabilizer rank of [[S0001]]?

## Description

A quasi-polynomial relaxation of [[S42221]]. A positive answer gives WTE [[S42080]] with $A=\log_2\frac43$ ([[S42227]]), hence the fixed-error goal [[S41800]] with every exponent below $1/\sqrt{2c\log_215}$, which exceeds $2$ exactly when $c<\frac1{8\log_215}$. A positive answer to [[S42221]] gives a positive answer here for every $c>0$ ([[S42228]]).

Where it sits:
- The threshold $\frac1{8\log_215}$ is the distillation threshold of [[S42081]] at the WTE scale; it does not depend on the error exponent used.
- The best unconditional bound is $\Psi_2\ge2^{-4\sqrt{2sL_s}-8}$ ([[S41401]](1)), exponential in $\sqrt s$ rather than in $\log^2s$.
- Every known calibration is polynomial (degree at least $3.40$ by [[S41480]](2)), so no known family rules out any $c>0$.
- Since $\Psi_2\ge F_S^4\ge\xi^{-4}$ ([[S41480]](3)), a bound $\log_2\xi(f)\le c''\log_2^2\chi(f)+O(1)$ with $c''<\frac1{32\log_215}$, or the same bound for $-\log_2F_S$, would answer it.
- By [[S41400]](4), $\Psi_q\le\Psi_2$ for $q\ge2$, so the same question for $\Psi_q$ with the same $c$ is no weaker.

## Evidence

`attacks/auto-S42226-sre-quasipoly-wte/README.md#01-quasi-polynomial-wte`.

## History

- 2026-12-02 stated by agent E (claim S42080, PR 88).
