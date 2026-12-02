---
id: S42083
aliases: [S42083]
kind: theorem
title: reduction - TE (S41583) implies WTE (S42080) with A = B
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41583-oai26-price-robustness
uses: [S0001, S0040]
assumes: [S41583]
concludes: [S42080]
related: [S42081, S41584]
proofs: [attacks/auto-S41583-oai26-price-robustness/01-wte-dictionary.md]
referees: [attacks/auto-S41583-oai26-price-robustness/03-referee-S42083.md]
superseded_by:
tags: [reduction, T-state, approximate-rank, auto-S41583]
lean:
statement_sha: 56baff69063b94de
---

## Statement

If [[S41583]] holds with constants $B>0$ and $c'>0$, then [[S42080]] holds with $A=B$ and any $C>2\sqrt{2B\log_215}$.

## Description

Proof. TE gives $\chi_{2^{-Bk}}(T^{\otimes k})\ge2^{c'k}$ for every $k\ge1$, and $c'k\ge C\sqrt k$ as soon as $k\ge(C/c')^2$. (Corollary C of the proof file.)

It places WTE between TE and the fixed-error goal: TE implies WTE, and WTE implies [[S41800]] by [[S42081]].

## Evidence

`attacks/auto-S41583-oai26-price-robustness/01-wte-dictionary.md`, Corollary C.

## History

- 2026-12-02 created and proved by agent B (pull request 18). Not refereed.
- 2026-12-02 referee (`attacks/auto-S41583-oai26-price-robustness/03-referee-S42083.md`, fresh-context subagent): Correct. Status set to refereed.
