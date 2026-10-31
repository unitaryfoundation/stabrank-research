---
id: S0017
aliases: [S0017]
kind: theorem
title: chi(T^7) >= 7
status: refereed
date: 2026-09-19
round: attacks/round16-ideas
uses: [S0012, S0016]
proofs: [attacks/round16-ideas/README.md]
tags: [T-state, lower-bound, exact-values]
referees: [attacks/round36-referee/referee-N75.md]
statement_sha: 58033048b5b21058
---

## Statement

$\chi(T^{\otimes7})\ge7$.

## Description

Immediate from [[S0016]] at $n=7$ and $\chi(\mathrm{cat}_7)=6$ ([[S0012]]). Together with [[S0013]]: $7\le\chi(T^{\otimes7})\le9$. The same argument gives $\chi(T^{\otimes9}),\chi(T^{\otimes10})\ge8$ and $\chi(\mathrm{cat}_9)\ge7$.

## Evidence

`attacks/round16-ideas/README.md`.

## History

- 2026-10-02 card created (seed).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N75.md`): Correct. $n=7$ of S0016 with $\chi(\mathrm{cat}_7)\ge6$ from S0012, which is in `uses`. S0018 with S0011 gives the same bound independently. |
