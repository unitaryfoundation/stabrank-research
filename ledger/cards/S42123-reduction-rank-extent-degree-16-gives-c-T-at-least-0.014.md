---
id: S42123
aliases: [S42123]
kind: theorem
title: reduction - rank-extent of degree 16 (S42122) gives chi(T^n) >= 2^(7n/500) for every n, the exact goal S41810
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S39565-dual-witness
uses: [S0001, S0040, S2301, S4550, S42121]
assumes: [S42122]
concludes: [S41810]
related: [S42120, S41816]
proofs: [attacks/auto-S39565-dual-witness/01-polynomial-rank-extent.md]
referees: [attacks/auto-S39565-dual-witness/03-referee-S42121-S42123.md, attacks/auto-S39565-dual-witness/04-referee-S42121-S42123.md]
superseded_by:
tags: [extent, rank-extent, T-state, exponent, reduction]
lean:
statement_sha: de75142b12948d06
---

## Statement

Assume [[S42122]]. Then $\chi(|T\rangle^{\otimes n})\ge2^{7n/500}$ for every integer $n\ge1$.

## Description

By [[S42121]](2) at $\delta=0$ with $C=16$, $\chi(T^{\otimes N})\ge A^{-1/16}2^{\kappa N}$ with $\kappa=\log_2(4-2\sqrt2)/16=0.014278\ldots>0.014$. If $\chi(T^{\otimes n})<2^{0.014n}$ for some $n$, submultiplicativity $\chi(a\otimes b)\le\chi(a)\chi(b)$ gives $\chi(T^{\otimes mn})<2^{0.014mn}$ for all $m$, contradicting the lower bound for large $m$. The constant $A$ disappears by this tensor-power step.

[[S42121]] enters as a proved implication: [[S42122]] is its hypothesis with $C=16$.

## Evidence

`attacks/auto-S39565-dual-witness/01-polynomial-rank-extent.md`, Theorem 3.

## History

- 2026-12-02 proved by agent C (claim S39565).
- 2026-12-02 refereed Correct by a fresh-context referee (`03-referee-S42121-S42123.md`).
- 2026-12-02 second independent referee Correct (`04-referee-S42121-S42123.md`).
