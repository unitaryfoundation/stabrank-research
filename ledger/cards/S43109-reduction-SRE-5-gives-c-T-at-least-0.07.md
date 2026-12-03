---
id: S43109
aliases: [S43109]
kind: theorem
title: reduction - stabilizer Renyi moment of degree 5 (S43108) gives chi(T^n) >= 2^(7n/100) for every n, the goal S43105
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S43105-degree-thresholds
uses: [S42220]
assumes: [S43108]
concludes: [S43105]
related: [S42219, S42221]
proofs: [attacks/auto-S43105-degree-thresholds/README.md]
referees: [attacks/auto-S43105-degree-thresholds/referees.md#02-referee]
superseded_by:
tags: [stabilizer-renyi, T-state, exponent, reduction]
lean:
statement_sha: 123a4548f783005f
---

## Statement

Assume [[S43108]]. Then $\chi(|T\rangle^{\otimes n})\ge2^{n\log_2(4/3)/5}\ge2^{7n/100}$ for every integer $n\ge1$.

## Description

This is [[S42220]](1) with $q=2$ and $C=5$. There $\lambda_q=-\log_2(\frac12+2^{-q})$, and $\lambda_2=\log_2\frac43$. [[S43108]] is exactly its hypothesis at $q=2$, $C=5$, and $\lambda_2/5=0.0830075\ldots>7/100$.

## Evidence

`attacks/auto-S43105-degree-thresholds/README.md#01-thresholds`, Proposition 2.

## History

- 2026-12-02 proved by agent D (claim S43105, PR 104).
- 2026-12-02 refereed Correct by a fresh-context referee (`02-referee.md`).
