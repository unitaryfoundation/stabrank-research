---
id: S48203
aliases: [S48203]
kind: theorem
title: "Changing the marked coordinates gives a fixed-error T lower exponent of 0.00868469116"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47922, S47924, S47925, S48202]
assumes: []
concludes: []
related: [S47912, S47921, S47961]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/SPLIT.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/verify_coupling.py, attacks/auto-S47922-two-sided/verify_split.py, attacks/auto-S47922-two-sided/split.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: 23d3511768f41732
---

## Statement

Under [[S47912]], put $c=321298221413734557483/36995929413928286500000$. For each $n\ge1$, nonzero $n$-qubit vector $v$ and $0\le\delta<1$,
$$
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge (1-\delta^2)2^{cn}.
$$
For each fixed $0\le\delta<1$ the approximate rank is at least $2^{0.00868469116n}$ for all sufficiently large $n$ ([[S0001]], [[S0040]]).

## Description

Insert the rate and direction from S48202 in the two-sided estimate. Use the circle pair (2963,11243) for the triangle, then apply the squared fidelity argument for all lengths.

## Evidence

SPLIT.md, Section 4 and README.md, Sections 1–6. The check includes the rational exponent and the strict decimal comparison. The external planar comparison remains an unchecked input.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
