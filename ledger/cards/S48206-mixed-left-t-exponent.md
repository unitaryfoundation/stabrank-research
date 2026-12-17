---
id: S48206
aliases: [S48206]
kind: theorem
title: "Mixed block sizes give a fixed-error T lower exponent of 0.00868510330"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47922, S47924, S47925, S48205]
assumes: []
concludes: []
related: [S48203]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/SPLIT.md, attacks/auto-S47922-two-sided/MIXTURE.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/verify_coupling.py, attacks/auto-S47922-two-sided/verify_split.py, attacks/auto-S47922-two-sided/verify_mixture.py, attacks/auto-S47922-two-sided/mixture.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: b786dba31b4832b4
---

## Statement

Under [[S47912]], put $c=27658945958538723061529/3184642139502061680000000$. For each $n\ge1$, nonzero $n$-qubit vector $v$ and $0\le\delta<1$,
$$
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}.
$$
For each fixed $0\le\delta<1$ the approximate rank is at least $2^{0.00868510330n}$ for all sufficiently large $n$ ([[S0001]], [[S0040]]).

## Description

Use the code from S48205 and the circle pair (6718,25423) for the triangle in the two-sided reconstruction. The squared fidelity argument extends the bound from compatible multiples to all lengths.

## Evidence

MIXTURE.md, Section 6 and README.md, Sections 1–6. The verifier evaluates the rational exponent and the strict decimal comparison. The external planar comparison remains an unchecked input.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
