---
id: S35549
aliases: [S35549]
kind: theorem
title: reduction - S0338 (gamma(m,m) = Omega(m^2)) implies S34138, with chi(W_m (x) W_m (x) W_m) = Omega(m^2)
status: deprecated
priority: normal
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0004, S0320]
assumes: [S0338]
concludes: [S34138]
related: [S33281, S35547]
proofs: [attacks/round53-pg/10-triple-product.md]
referees: []
superseded_by: S35691
tags: [W-state, product, reduction, third-layer]
lean:
statement_sha: ba3ffa4d65096900
---

## Statement

If S0338 holds, then there is $c>0$ with $\chi(W_m\otimes W_m\otimes W_m)\ge c\,m^2$ for all $m\ge1$; in particular S34138 holds with $\epsilon=1$.

## Description

The product bra $\langle1|_v\bigotimes_{u\ne v}\langle0|_u$ on the qubits of one block sends $W_m^{\otimes3}$ to $W_m\otimes W_m$ and stabilizer states to stabilizer states or $0$, so $\chi(W_m^{\otimes3})\ge\gamma(m,m)$; and S0338 is equivalent to $\gamma(m,m)=\Omega(m^2)$ ([[S0320]]: $c^{**}/4\le c^*_2\le c^{**}/2$). More generally any superlinear lower bound on $\gamma(m,m)$ gives S34138 with the same exponent. No converse is known: a positive answer to the open conditional S35548 would give "S34138 $\Rightarrow$ $\gamma(m,m)$ is not $O(m)$".

## Evidence

`attacks/round53-pg/10-triple-product.md`, Lemma 1.1(b) and Proposition 1.5(a).

## History

- 2026-11-22 created in round 53 by line 10.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); deprecated in favour of S35691 (referee).
