---
id: S47961
aliases: [S47961]
kind: theorem
title: "Neighboring choices give the fixed-error T lower exponent 0.00868451234"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47922, S47924, S47925, S47960]
assumes: []
concludes: []
related: [S47912, S47921, S47957]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/entropy.json, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/verify_coupling.py]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: 6cac7bdfff78eaad
---

## Statement

Under [[S47912]], put $c=23546147355444207215353/2711280314177876400000000$. For each $n\ge1$, nonzero $n$-qubit vector $v$ and $0\le\delta<1$,
$$
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}.
$$
For each fixed $0\le\delta<1$ the approximate rank is at least $2^{0.00868451234n}$ for all sufficiently large $n$ ([[S0001]], [[S0040]]).

## Description

Use S47960 in the two independent reconstructions with the triangle direction from (983,3734). Apply the squared fidelity argument at every length.

## Evidence

COUPLING.md, Section 5 and README.md, Sections 1–6. The verifier checks the exact fraction and the strict decimal inequality. The planar comparison remains an unchecked input.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
