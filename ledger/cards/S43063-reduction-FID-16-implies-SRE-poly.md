---
id: S43063
aliases: [S43063]
kind: theorem
title: reduction - stabilizer fidelity of degree 16 (S43060) implies the polynomial stabilizer-Renyi bound S42221, with constants A^4 and 64
status: refereed
priority: normal
date: 2026-12-02
round: attacks/auto-S41810-fidelity-degree-16
uses: [S0040, S41400]
assumes: [S43060]
concludes: [S42221]
related: [S42223, S41800, S42219]
proofs: [attacks/auto-S41810-fidelity-degree-16/README.md]
referees: [attacks/auto-S41810-fidelity-degree-16/referees.md#03-referee-s43063]
superseded_by:
tags: [fidelity, stabilizer-renyi, reduction, NORM-BASED]
lean:
statement_sha: 2151f9a966b578e1
---

## Statement

Assume [[S43060]] with constant $A$. Then every unit vector $|v\rangle\in(\mathbb C^2)^{\otimes n}$, for every $n\ge1$, satisfies $\Psi_2(|v\rangle)\ge A^{-4}\chi(|v\rangle)^{-64}$, so [[S42221]] has a positive answer with constants $A^4$ and $C=64$.

## Description

By [[S41400]](4), $\Psi_2(v)\ge F(v)^4$ for unit $v$, with $F$ the stabilizer fidelity of [[S0040]] (the $F_S$ of [[S41400]](4)). [[S43060]] gives $F(v)^4\ge A^{-4}\chi(v)^{-64}$.

Through [[S42223]] and the refereed chain from [[S41583]] to [[S41800]], this puts [[S43060]] on a chain to the fixed-error goal.

## Evidence

`attacks/auto-S41810-fidelity-degree-16/README.md#01-fidelity-degree-16`, Proposition 4.

## History

- 2026-12-02 proved by agent D (claim S41810, PR 101), on a referee's suggestion.
- 2026-12-02 refereed Correct by a fresh-context referee (`03-referee-S43063.md`).
