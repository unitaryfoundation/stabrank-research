---
id: S47932
aliases: [S47932]
kind: theorem
title: "Fixing 25 Reed–Muller positions gives a fixed-error T lower exponent of 0.00866523"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47920, S47922, S47924, S47930, S47931]
assumes: []
concludes: []
related: [S47912, S47921, S47925, S47926, S41814]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: 83a8d59912dcd453
---

## Statement

Put $c=16104879678163/1858561403437500$. Every nonzero $n$-qubit vector $v$ satisfies
$$
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
$$
Consequently $\chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}$ for all $n\ge1$ and $0\le\delta<1$. For each fixed such $\delta$ this gives $\chi_\delta(T^{\otimes n})\ge2^{0.00866523n}$ eventually ([[S0001]], [[S0040]]).

## Description

NORM-BASED. In [[S47931]] choose the same 25 marked positions in every block. The full marked weight distribution replaces the average over choices of positions. Pair the marks at random as before. The transport bound [[S47930]] uses 23 directions and the same unchecked comparison [[S47912]].

## Evidence

Section 11 gives the coordinates and directions. The verifier computes all coefficients by enumerating the words of RM(2,7), checks the polynomial inequalities on 32 subintervals by exact arithmetic and checks the stated rate.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
