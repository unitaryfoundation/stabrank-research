---
id: S47951
aliases: [S47951]
kind: lemma
title: "A two-coordinate correction for the cost of atypical returns"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S47950, S47945, S47938]
assumes: []
concludes: []
related: [S47947]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/TILTS.md, attacks/auto-S47922-two-sided/AVERAGE.md, attacks/auto-S47922-two-sided/verify.py, attacks/auto-S47922-two-sided/verify_returns.py, attacks/auto-S47922-two-sided/verify_tilts.py, attacks/auto-S47922-two-sided/verify_average.py, attacks/auto-S47922-two-sided/average.json]
referees: []
superseded_by:
tags: [approximate-rank, partial-swap, norm-based]
statement_sha: b94a6f985a4e243c
---

## Statement

In the setting of [[S47950]], use the counting polynomials and constants of AVERAGE.md, Sections 4–5, with $\kappa_i l_i^2>B_i'$ for both coordinates. The first moment on a joint row is controlled by the two polynomials at the anchor with a multiplier $\exp(25m\Lambda)$ up to polynomial factors. In particular the sufficient test for that row is
$$
 \frac{L_*^{24}R(t)^{25}e^{25\Lambda}}{(1+t^2)^{600}}<2^{821-5072(\rho+d)} .
$$
This test does not require independence between the two empirical means.

## Description

The choice of a right block affects both return averages. We retain the cost of drawing a type with those averages under the tilted right distribution.

## Evidence

AVERAGE.md, equations (4)–(8). Bound each coordinate by its own exponential moment, take a weighted geometric mean and complete the two squares.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
