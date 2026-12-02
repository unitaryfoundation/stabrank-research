---
id: S43060
aliases: [S43060]
kind: conjecture
title: Conj FID_16 - stabilizer fidelity of degree 16, F(v) >= A^(-1) chi(v)^(-16) for every unit vector v
status: stated
priority: normal
date: 2026-12-02
round: attacks/auto-S41810-fidelity-degree-16
uses: [S0001, S0040]
related: [S42122, S42123, S42132, S42219, S42221, S41810, S43105, S43103, S42214]
proofs: []
referees: []
superseded_by:
tags: [fidelity, rank-extent, conjecture, open, NORM-BASED]
lean:
statement_sha: 7592e463604a1698
---

## Statement

There is a constant $A\ge1$ such that every unit vector $|v\rangle\in(\mathbb C^2)^{\otimes n}$, for every $n\ge1$, satisfies $F(|v\rangle)\ge A^{-1}\chi(|v\rangle)^{-16}$, with $F$ the stabilizer fidelity of [[S0040]] and $\chi$ the stabilizer rank of [[S0001]].

## Description

A positive answer gives the polynomial stabilizer-Renyi bound [[S42221]] with degree 64 ([[S43063]]), hence the fixed-error goal [[S41800]] through refereed reductions. It also gives $c_T\ge\log_2(4-2\sqrt2)/16=0.014278\ldots$ ([[S43061]]), the benchmark of [[S41810]], without the unchecked import [[S43101]] on which [[S43103]] rests; the exponent is the same as in [[S42123]]. It is implied by the rank-extent conjecture of degree 16 [[S42122]] ([[S43062]]), through $F\ge1/\xi$; the converse is not known.

Where it sits:
- Degree 16 is the largest integer degree that reaches $0.014$: degree $D$ gives $c_T\ge\log_2(4-2\sqrt2)/D$, above $0.014$ exactly when $D<16.317$. The successor goal [[S43105]] ($c_T\ge0.07$) would need $D\le3.26$.
- Since $\Psi_2\ge F^4$ ([[S41400]](4)), a fidelity bound of degree $29/4$ implies [[S42219]] (stabilizer-Renyi degree 29); the converse loses an inexplicit constant factor in the degree, so FID_16 and [[S42219]] are not known to be comparable.
- The Kerdock multiplexer of [[S41480]](1) has $F\le\frac1s+2^{-m}$ at rank $s$, so no degree below 1 is admissible. The rank-2 state of [[S42214]] has $F=1/\xi=5/12$; if $F$ is multiplicative on its tensor powers (not checked), every admissible degree is at least $\log_2(12/5)=1.263$.
- Pending in PR 97 (not cited as a card here): FID_16 is the degree-16 case of the polynomial fidelity question FID_poly, which that pull request shows equivalent to [[S42221]].

## Evidence

`attacks/auto-S41810-fidelity-degree-16/README.md#01-fidelity-degree-16`.

## History

- 2026-12-02 stated by agent D (claim S41810, PR 101).
