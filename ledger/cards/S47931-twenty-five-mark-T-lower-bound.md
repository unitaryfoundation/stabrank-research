---
id: S47931
aliases: [S47931]
kind: theorem
title: "Grouping partial swaps by the number of marked ones gives fixed-error T lower exponent 0.008664"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47920, S47922, S47924, S47930]
assumes: []
concludes: []
related: [S47912, S47921, S47925, S47926, S41814]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: f0664ef68a27f7a7
---

## Statement

Set $c=4440973777247/512577468750000$. For every $n\ge1$ and every nonzero $n$-qubit vector $v$,
$$
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
$$
In particular $\chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}$ for $0\le\delta<1$. For each fixed such $\delta$ this gives $\chi_\delta(T^{\otimes n})\ge 2^{0.008664n}$ eventually ([[S0001]], [[S0040]]).

## Description

NORM-BASED. Mark 25 positions of each Reed–Muller block and pair all marks as in [[S47924]]. The number of marked ones before deletion determines which of 17 inner rectangles to use for the partial swap. Apply [[S47930]] with the reconstruction in [[S47922]], then [[S47920]] for all lengths. This improves [[S47926]] with the same unchecked comparison [[S47912]].

## Evidence

Sections 10.2–10.3. The verifier proves all 17 degree-50 inequalities by exact coefficient tests on 22 intervals. It checks the final fraction and the strict comparison to 0.008664.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
