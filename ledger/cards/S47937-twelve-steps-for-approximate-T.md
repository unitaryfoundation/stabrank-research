---
id: S47937
aliases: [S47937]
kind: theorem
title: "Twelve nested covers give a fixed-error T lower exponent of 0.0086801805"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47920, S47922, S47924, S47930, S47931, S47932, S47933, S47936]
assumes: []
concludes: []
related: [S47912, S47921, S47935]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: 15e010a802202477
---

## Statement

Let $c=1173015548044327122431/135137229808911000000000$. Under [[S47912]], for any nonzero $n$-qubit vector $v$,
$$
 \chi(v)\ \ge\ 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
$$
In particular $\chi_\delta(T^{\otimes n})\ge(1-\delta^2)2^{cn}$ for $n\ge1$ and $0\le\delta<1$. At fixed $\delta$ this gives $\chi_\delta(T^{\otimes n})\ge 2^{0.0086801805n}$ for all sufficiently large $n$ ([[S0001]], [[S0040]]).

## Description

NORM-BASED. Apply the nested covers from [[S47936]] with up to twelve steps. The two block lengths can use different probabilities because we choose the number of omitted blocks separately for each type. The planar comparison [[S47912]] remains an unchecked input.

## Evidence

Section 15 gives the parameters and rounding argument. The verifier recomputes both marked enumerators and checks inequality (18) on 24 pieces covering all 19 intervals.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
