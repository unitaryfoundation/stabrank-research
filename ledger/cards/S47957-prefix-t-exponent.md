---
id: S47957
aliases: [S47957]
kind: theorem
title: "Counting the selection steps gives the fixed-error T lower exponent 0.00868438653"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47922, S47924, S47925, S47956]
assumes: []
concludes: []
related: [S47912, S47921, S47952]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/entropy.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: ac63b05ddd22376e
---

## Statement

Under [[S47912]], put $c=4060987751010465853/467619414973200000000$. For each $n\ge1$, nonzero $n$-qubit vector $v$ and $0\le\delta<1$,
$$
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}.
$$
For each fixed $0\le\delta<1$ the approximate rank is at least $2^{0.00868438653n}$ for all sufficiently large $n$ ([[S0001]], [[S0040]]).

## Description

Use the swap rate S47956 with the two independent reconstructions and the triangle direction from (407,1546). Apply the fidelity argument at finite lengths.

## Evidence

ENTROPY.md, Section 7 and README.md, Sections 1–6. The strict inequality for the rate uses the exact fraction. The planar comparison remains an unchecked input.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
