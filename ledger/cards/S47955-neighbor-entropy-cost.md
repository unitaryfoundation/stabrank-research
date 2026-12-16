---
id: S47955
aliases: [S47955]
kind: lemma
title: "Eliminating both empirical distributions of neighbor counts"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47953, S47954]
assumes: []
concludes: []
related: [S47951]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/ENTROPY.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_entropy.py, attacks/auto-S47922-two-sided/entropy.json]
referees: []
superseded_by:
tags: [T-state, approximate-rank, partial-swap, norm-based, planar-stability]
statement_sha: cb3f967e30470af3
---

## Statement

In the interior of the box of ENTROPY.md, Section 6, use the positive reference tables and conditional label laws of Sections 4–5. When both side parameters $\omega$ are below one, an upper bound per edge for the charge of [[S47953]] up to $o(1)$ is (2) of ENTROPY.md with the three degree and edge divergences omitted, plus $K_0$ and one copy of (7) per side. The binary penalty for the joint zero fractions remains.

## Description

Center the interaction between the neighbors of a matched pair and use the divergence of its two counts to bound the exponential moment. The remaining two squared deviations on each side can be bounded by changing the binomial distribution and reserving part of its relative entropy.

## Evidence

ENTROPY.md, Sections 4–5. The calculation separates the marginal errors of the prefix probabilities from the errors of the means on the edges.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
