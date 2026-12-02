---
id: S43107
aliases: [S43107]
kind: theorem
title: reduction - stabilizer fidelity of degree 3 (S43106) gives chi(T^n) >= 2^(7n/100) for every n, the goal S43105
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S43105-degree-thresholds
uses: [S0001, S0040, S4550]
assumes: [S43106]
concludes: [S43105]
related: [S42123, S41812]
proofs: [attacks/auto-S43105-degree-thresholds/README.md]
referees: [attacks/auto-S43105-degree-thresholds/referees.md#02-referee]
superseded_by:
tags: [fidelity, T-state, exponent, reduction, NORM-BASED]
lean:
statement_sha: 8850ddc0f9c86749
---

## Statement

Assume [[S43106]]. Then $\chi(|T\rangle^{\otimes n})\ge2^{\theta n/3}\ge2^{7n/100}$ for every integer $n\ge1$, where $\theta=\log_2(4-2\sqrt2)$.

## Description

[[S4550]] at $\ell=n$ (every $n$-qubit stabilizer state is the code of a stabilizer group of order $2^n$ without $-I$) gives $F(T^{\otimes n})\le\cos^{2n}\frac\pi8=2^{-\theta n}$, since $1/\cos^2\frac\pi8=4-2\sqrt2$. Then [[S43106]] at the unit vector $T^{\otimes n}$ gives $\chi(T^{\otimes n})\ge A^{-1/3}2^{\theta n/3}$.

The constant $A$ disappears by the tensor-power step of [[S42123]]. Suppose $\chi(T^{\otimes n_0})=2^{(\theta/3-\eta)n_0}$ with $\eta>0$. Then $\chi(T^{\otimes mn_0})\le\chi(T^{\otimes n_0})^m$ contradicts the bound once $\eta mn_0>\log_2A/3$. Finally, $\theta/3=0.0761489\ldots>7/100$.

## Evidence

`attacks/auto-S43105-degree-thresholds/README.md#01-thresholds`, Proposition 1.

## History

- 2026-12-02 proved by agent D (claim S43105, PR 104).
- 2026-12-02 refereed Correct by a fresh-context referee (`02-referee.md`).
