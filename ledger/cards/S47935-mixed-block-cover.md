---
id: S47935
aliases: [S47935]
kind: theorem
title: "A joint matching of affine and quadratic blocks gives fixed-error T lower exponent 0.00867751"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47920, S47922, S47924, S47930, S47931, S47932, S47933]
assumes: []
concludes: []
related: [S47912, S47921, S47926, S47934]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: 766773f405a46802
---

## Statement

Put $c=794797649372329/91592778615000000$. Every nonzero $n$-qubit vector $v$ satisfies
$$
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
$$
Consequently $\chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}$ for all $n\ge1$ and $0\le\delta<1$. For each fixed such $\delta$ this gives $\chi_\delta(T^{\otimes n})\ge 2^{0.00867751n}$ eventually ([[S0001]], [[S0040]]).

## Description

NORM-BASED. Take six copies of the marked evaluation code of [[S47932]] for every copy of the affine functions on four bits. Mark an affine basis of five positions in every short block. Use one matching across all marked positions and apply the cover of [[S47933]] only to long blocks. The comparison [[S47912]] remains an unchecked input.

## Evidence

Section 13. The verifier checks the affine enumerator, all sixteen rows of directions, the degree-310 comparisons on seventeen pieces and the final rational rate.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
