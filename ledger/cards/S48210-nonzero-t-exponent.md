---
id: S48210
aliases: [S48210]
kind: theorem
title: "Allowing swaps in selected blocks gives a fixed-error T lower exponent of 0.00868523623"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47922, S47924, S47925, S48209]
assumes: []
concludes: []
related: [S48206]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/SPLIT.md, attacks/auto-S47922-two-sided/MIXTURE.md, attacks/auto-S47922-two-sided/NONZERO.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/verify_coupling.py, attacks/auto-S47922-two-sided/verify_split.py, attacks/auto-S47922-two-sided/verify_mixture.py, attacks/auto-S47922-two-sided/verify_nonzero.py, attacks/auto-S47922-two-sided/mixture.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: 6e5193eeb1999f2f
---

## Statement

Under [[S47912]], put $c=1346489565969950784091/155032002617664048000000$. For every $n\ge1$, nonzero $n$-qubit vector $v$ and $0\le\delta<1$,
$$
 \chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2},
 \qquad
 \chi_\delta(T^{\otimes n})\ge(1-\delta^2)\,2^{cn}.
$$
For fixed $0\le\delta<1$ the approximate rank is at least $2^{0.00868523623n}$ for all sufficiently large $n$ ([[S0001]], [[S0040]]).

## Description

Use S48209 in the two-sided reconstruction with circle pair (6718,25423) for the short side. The squared fidelity bound extends from compatible lengths to all lengths.

## Evidence

NONZERO.md, Section 5 and README.md, Sections 1–6. The final comparison is rational. The external planar comparison is an unchecked input.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
