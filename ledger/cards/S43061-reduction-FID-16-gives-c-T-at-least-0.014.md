---
id: S43061
aliases: [S43061]
kind: theorem
title: reduction - stabilizer fidelity of degree 16 (S43060) gives chi(T^n) >= 2^(7n/500) for every n, the benchmark of S41810, without the import S43101
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41810-fidelity-degree-16
uses: [S0001, S0040, S4550]
assumes: [S43060]
concludes: [S41810]
related: [S42123, S42122, S42220, S43103, S43105]
proofs: [attacks/auto-S41810-fidelity-degree-16/README.md]
referees: [attacks/auto-S41810-fidelity-degree-16/referees.md#02-referee]
superseded_by:
tags: [fidelity, T-state, exponent, reduction, NORM-BASED]
lean:
statement_sha: 678fd5246a5dda51
---

## Statement

Assume [[S43060]]. Then $\chi(|T\rangle^{\otimes n})\ge2^{7n/500}$ for every integer $n\ge1$.

## Description

Let $\theta=\log_2(1/\cos^2\frac\pi8)=\log_2(4-2\sqrt2)=0.2284467\ldots$. [[S4550]] at $\ell=n$ (a stabilizer state is the code of a stabilizer group of order $2^n$ without $-I$) gives $F(T^{\otimes n})\le\cos^{2n}\frac\pi8=2^{-\theta n}$. [[S43060]] at the unit vector $T^{\otimes n}$ then gives $\chi(T^{\otimes n})\ge A^{-1/16}2^{\theta n/16}$.

The constant $A$ disappears by the tensor-power step of [[S42123]]: if $\chi(T^{\otimes n_0})=2^{(\theta/16-\eta)n_0}$ with $\eta>0$, then $\chi(T^{\otimes mn_0})\le\chi(T^{\otimes n_0})^m$ contradicts the lower bound once $\eta mn_0>\log_2A/16$. So $\chi(T^{\otimes n})\ge2^{\theta n/16}$ for every $n$, and $\theta/16=0.014278\ldots>7/500$.

## Evidence

`attacks/auto-S41810-fidelity-degree-16/README.md#01-fidelity-degree-16`, Proposition 2.

## History

- 2026-12-02 proved by agent D (claim S41810, PR 101).
- 2026-12-02 refereed Correct by a fresh-context referee (`02-referee.md`); title reworded on its advice, since S41810 is answered by [[S43103]].
