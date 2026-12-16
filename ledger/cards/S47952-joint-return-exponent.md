---
id: S47952
aliases: [S47952]
kind: theorem
title: "Joint selection gives the fixed-error T lower exponent 0.00868412305"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47922, S47924, S47925, S47938, S47945, S47951]
assumes: []
concludes: []
related: [S47912, S47921, S47946, S47948]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/TILTS.md, attacks/auto-S47922-two-sided/AVERAGE.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_average.py, attacks/auto-S47922-two-sided/average.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: 97ca0bd152cca78b
---

## Statement

Under [[S47912]], put $c=3262437233994228721/375678374673900000000$. For every $n\ge1$, nonzero $n$-qubit vector $v$ and $0\le\delta<1$,
$$
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}.
$$
At each fixed $0\le\delta<1$, rank is at least $2^{0.00868412305n}$ for all sufficiently large $n$ ([[S0001]], [[S0040]]).

## Description

Use the uniform matching with the joint cover on the most expensive rows. Combine it with the earlier tests elsewhere. The resulting lower exponent exceeds the biased matching estimate S47948.

## Evidence

AVERAGE.md, Section 6. The verifier uses a rational bound on each of 833 pieces, including 183 rows with joint selection before subdivision. The asymptotic argument and the planar comparison require independent review.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
