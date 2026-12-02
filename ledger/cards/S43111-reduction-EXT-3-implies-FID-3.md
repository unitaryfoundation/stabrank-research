---
id: S43111
aliases: [S43111]
kind: theorem
title: reduction - rank-extent of degree 3 (S43110) implies stabilizer fidelity of degree 3 (S43106), through F >= 1/xi
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S43105-degree-thresholds
uses: [S0001, S0040, S2301]
assumes: [S43110]
concludes: [S43106]
related: [S42135, S41480]
proofs: [attacks/auto-S43105-degree-thresholds/README.md]
referees: [attacks/auto-S43105-degree-thresholds/referees.md#02-referee]
superseded_by:
tags: [fidelity, rank-extent, reduction, NORM-BASED]
lean:
statement_sha: 2fcedc7c7a4dade0
---

## Statement

Assume [[S43110]] with constant $A$. Then [[S43106]] holds with the same constant $A$.

## Description

Let $v$ be a unit vector and $v=\sum_ic_i\phi_i$ any stabilizer decomposition. Then $1=|\sum_ic_i\langle v|\phi_i\rangle|\le(\sum_i|c_i|)\sqrt{F(v)}$, so $F(v)\ge1/\xi(v)$ with the extent of [[S2301]]. This is the step of [[S42135]], also recorded in [[S41480]](3). With $k=\chi(v)$, [[S43110]] gives $\xi(v)\le A\chi(v)^3$, hence $F(v)\ge A^{-1}\chi(v)^{-3}$.

## Evidence

`attacks/auto-S43105-degree-thresholds/README.md#01-thresholds`, Proposition 3.

## History

- 2026-12-02 proved by agent D (claim S43105, PR 104).
- 2026-12-02 refereed Correct by a fresh-context referee (`02-referee.md`).
