---
id: S47928
aliases: [S47928]
kind: theorem
title: "Two-sided reconstruction gives a small-error CCZ lower rate above 0.0587595"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47912, S47915, S47922, S47923]
assumes: []
concludes: []
related: [S47906, S47914, S47925]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [approximate-rank, partial-swap, norm-based, planar-stability, lower-bound, CCZ]
statement_sha: bd3d0c73710ad13e
---

## Statement

If $\delta_m\le2^{-0.0576m}$ then
$$
 \liminf_{m\to\infty}\frac{\log_2\chi_{\delta_m}(CCZ^{\otimes m})}m
 \ge \frac{516195545888809}{8784883720000000}>0.0587595 .
$$

## Description

Use only columns isolated from the other ideal labels in the sector. Their off-diagonal contribution comes entirely from faults. This gives an extra squared-error factor on each side of the product of errors in [[S47923]]. It improves [[S47906]] under the same comparison [[S47912]] and at a looser error tolerance. The fixed-error rate in [[S47925]] is a different regime.

## Evidence

Section 9.1, equation (9), with the first set of parameters in Section 9.5 and one CCZ per pair. The verifier checks both margins and the rate by exact arithmetic.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
