---
id: S47926
aliases: [S47926]
kind: theorem
title: "Mixing eight and nine marked coordinates gives fixed-error T lower exponent 0.008523886"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47920, S47922, S47923]
assumes: []
concludes: []
related: [S47912, S47921, S47924, S47925, S41814]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: 960a83dba0e19e02
---

## Statement

Put $T=(|0\rangle+e^{i\pi/4}|1\rangle)/\sqrt 2$ and $c=337119181047991/39549939000000000$. For every $m\ge1$ and every nonzero $m$-qubit vector $v$,
$$
 \chi(v)\ge 2^{cm}\frac{|\langle T^{\otimes m},v\rangle|^2}{\|v\|_2^2}.
$$
In particular $\chi_\delta(T^{\otimes m})\ge (1-\delta^2)2^{cm}$ for all $0\le\delta<1$, and $\chi_\delta(T^{\otimes m})\ge2^{0.008523886m}$ for all sufficiently large $m$ at each such fixed $\delta$ ([[S0001]], [[S0040]]).

## Description

NORM-BASED. This improves the T estimate in [[S47925]]. Use three blocks of the code in [[S47924]] before puncturing, with $8,9,9$ marked coordinates. A single uniform perfect matching over all groups preserves the triple condition after imposing equalities and deleting the marks. This gives a degree-26 moment inequality. Apply [[S47922]] and [[S47923]] along multiples of 358 and use [[S47920]] to obtain the fidelity bound. The unchecked planar input [[S47912]] enters through [[S47923]].

## Evidence

Sections 6–8 of the proof. The verifier checks positive Bernstein coefficients on 14 intervals, the strict transport margin and the exact exponent using rational arithmetic.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
