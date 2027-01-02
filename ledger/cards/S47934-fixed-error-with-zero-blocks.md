---
id: S47934
aliases: [S47934]
kind: theorem
title: "Sending zero blocks directly gives a fixed-error T lower exponent of 0.00867617"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47920, S47922, S47924, S47930, S47931, S47932, S47933]
assumes: []
concludes: []
related: [S47912, S47921, S47925, S47926, S41814]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: 490cf722be84a0f2
---

## Statement

Put $c=147145865215531/16959764765400000$. Every nonzero $n$-qubit vector $v$ satisfies
$$
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
$$
Consequently $\chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}$ for all $n\ge1$ and $0\le\delta<1$. For each fixed such $\delta$ this gives $\chi_\delta(T^{\otimes n})\ge2^{0.00867617n}$ eventually ([[S0001]], [[S0040]]).

## Description

NORM-BASED. Use [[S47933]] with the fixed marks of [[S47932]]. A zero block after deletion has just one preimage, so the two factors for zero and nonzero blocks enter the weight enumerator before matching. The thirteen intervals use the same unchecked comparison [[S47912]].

## Evidence

Sections 12.3–12.4. The verifier computes the full marked weight enumerator, bounds the square and fourth roots with rational numbers, and checks the polynomial inequalities on 20 subintervals.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
