---
id: S47936
aliases: [S47936]
kind: theorem
title: "Four nested covers give a fixed-error T lower exponent of 0.008680069"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47920, S47922, S47924, S47930, S47931, S47932, S47933]
assumes: []
concludes: []
related: [S47912, S47921, S47934, S47935]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: a1c34ec07b95a49e
---

## Statement

Put $c=52071332708669657/5998953201756000000$. Every nonzero $n$-qubit vector $v$ satisfies
$$
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2}.
$$
Consequently $\chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}$ for all $n\ge1$ and $0\le\delta<1$. For each fixed such $\delta$ this gives $\chi_\delta(T^{\otimes n})\ge 2^{0.008680069n}$ eventually ([[S0001]], [[S0040]]).

## Description

NORM-BASED. Use the 25 marks from [[S47932]] on half the blocks and 24 marks on the other half. Choose a single matching. Apply the shared-identity estimate from [[S47933]] recursively at four successive rectangles. The comparison [[S47912]] remains an unchecked input.

## Evidence

Section 14 proves the recursion and the resulting bound. The verifier enumerates both marked weight distributions and checks 18 intervals on 21 pieces by rational arithmetic.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
