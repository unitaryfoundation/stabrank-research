---
id: S48213
aliases: [S48213]
kind: theorem
title: "A fixed-error T lower exponent of 0.00868535196 from the number of zero neighbors"
status: proved
priority: normal
date: 2026-12-17
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47922, S47924, S47925, S48212]
assumes: []
concludes: []
related: [S48210]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/COUPLING.md, attacks/auto-S47922-two-sided/SPLIT.md, attacks/auto-S47922-two-sided/MIXTURE.md, attacks/auto-S47922-two-sided/NONZERO.md, attacks/auto-S47922-two-sided/HITS.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/verify_coupling.py, attacks/auto-S47922-two-sided/verify_split.py, attacks/auto-S47922-two-sided/verify_mixture.py, attacks/auto-S47922-two-sided/verify_nonzero.py, attacks/auto-S47922-two-sided/verify_hits.py, attacks/auto-S47922-two-sided/mixture.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability, lower-bound]
statement_sha: f9f8b159c0e68e11
---

## Statement

Under [[S47912]], put $c=171880416928108795355779/19789689318761359920000000$. For every $n\ge1$, nonzero $n$-qubit vector $v$ and $0\le\delta<1$,
$$
\chi(v)\ge 2^{cn}\frac{|\langle T^{\otimes n},v\rangle|^2}{\|v\|_2^2},
\qquad
\chi_\delta(T^{\otimes n})\ge(1-\delta^2)2^{cn}.
$$
For fixed $0\le\delta<1$ the approximate rank is at least $2^{0.00868535196n}$ for all sufficiently large $n$ ([[S0001]], [[S0040]]).

## Description

Use S48212 in the two-sided reconstruction with the short-side pair (6718,25423). The squared fidelity statement applies at every length.

## Evidence

HITS.md, Section 6, using README.md, Sections 1–6. The finite check does not verify the asymptotic argument or the planar comparison.

## History

- 2026-12-17 proposed with a proof, awaiting independent review.
