---
id: S43062
aliases: [S43062]
kind: theorem
title: reduction - rank-extent of degree 16 (S42122) implies stabilizer fidelity of degree 16 (S43060), through F >= 1/xi
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41810-fidelity-degree-16
uses: [S0001, S0040, S2301]
assumes: [S42122]
concludes: [S43060]
related: [S42135, S42123]
proofs: [attacks/auto-S41810-fidelity-degree-16/README.md]
referees: [attacks/auto-S41810-fidelity-degree-16/referees.md#02-referee]
superseded_by:
tags: [fidelity, rank-extent, reduction, NORM-BASED]
lean:
statement_sha: 8b563840db5cfd47
---

## Statement

Assume [[S42122]] with constant $A$. Then [[S43060]] holds with the same constant $A$.

## Description

For a unit vector $v$ and any stabilizer decomposition $v=\sum_ic_i\phi_i$, $1=\sum_ic_i\langle v|\phi_i\rangle\le\big(\sum_i|c_i|\big)\sqrt{F(v)}$, so $F(v)\ge1/\xi(v)$ with the extent $\xi$ of [[S2301]] (the same step as in [[S42135]]). With $k=\chi(v)$, [[S42122]] gives $\xi(v)\le Ak^{16}$, hence $F(v)\ge A^{-1}\chi(v)^{-16}$.

## Evidence

`attacks/auto-S41810-fidelity-degree-16/README.md#01-fidelity-degree-16`, Lemma 1 and Proposition 3.

## History

- 2026-12-02 proved by agent D (claim S41810, PR 101).
- 2026-12-02 refereed Correct by a fresh-context referee (`02-referee.md`).
