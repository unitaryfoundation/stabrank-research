---
id: S48047
aliases: [S48047]
kind: theorem
title: "An improved conversion from capture to approximate rank and a threefold bound for joining two approximations"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S48042-adaptive-sampling
uses: [S0001, S0040, S48043]
assumes: []
concludes: []
related: [S41671, S41673]
proofs: [attacks/auto-S48042-adaptive-sampling/README.md, attacks/auto-S48042-adaptive-sampling/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, sparsification, upper-bound]
statement_sha: e3fb2dfffc92633e
---

## Statement

For $a=(1-\delta^2)/\delta^2$ and any stabilizer span of dimension $d$ capturing squared weight $c>0$ of $T^{\otimes n}$,
$$
 \chi_\delta(T^{\otimes n})\le d\max(1,\lceil a(1/c-1)\rceil)\le\max(1,a)d/c.
$$
For $0<\delta<1$ this implies
$$
 \chi_\delta(T^{\otimes(m+n)})\le
 \left\lceil 1+\frac1{1-\delta^2}\right\rceil
 \chi_\delta(T^{\otimes m})\chi_\delta(T^{\otimes n}).
$$

## Description

NORM-BASED. The factor in the product inequality is three for $0<\delta\le1/\sqrt2$. Use the Clifford sign average from [[S41671]] with independent samples followed by optimal rescaling. The improvement in [[S48043]] applies to the sorted coefficients of the projected vector as well.

## Evidence

Section 7, equations (9) and (10).

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
