---
id: S3104
aliases: [S3104]
kind: theorem
title: "S3103 (fixed-k = 7 stratified 4-overlap subcompleteness) implies S0622 and the goal S0023"
status: deprecated
priority: normal
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0047, S0052, S0065, S0302, S0303, S0623, S2343, S2643, S2669, S2805, S3100, S3101, S3102]
assumes: []
concludes: []
related: [S3103, S0622, S0023]
proofs: [attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md]
tags: [reduction, dicke-layer, k-7, super-quadratic, 4-overlap, goal]
superseded_by: S3911
statement_sha: a48cbda8817a63b2
---

## Statement

Assume `S3103` (Fixed-$k = 7$ Stratified $\mathrm{Ov}_4$ Subcompleteness). Then:

1. **Super-Quadratic Dicke Stabilizer Rank at Layer $k = 7$ (`S0622`):**
   $$\chi(D^n_7) \ge \Omega_\delta\!\left(\frac{n^{7/3}}{(\log n)^{7/3}}\right) = \Omega_\delta\!\left(n^{2.333\dots}\right) \gg n^2.$$
   In particular, `S0622` holds at $k = 7$ for every exponent $2 + \varepsilon < 7/3$.

2. **Super-Quadratic Magic-State Stabilizer Rank (`S0023`):**
   By the fixed-layer polynomial transfer theorem (`S0623`, `S0302`, `S0303`), the magic state $T^{\otimes m}$ satisfies
   $$\chi(T^{\otimes m}) \ge \Omega\!\left(\frac{m^{7/3}}{(\log m)^{7/3}}\right),$$
   resolving the main project goal `S0023`.

## Description

Proves that `S3103` (bounding the stratified 4-overlap locus $\mathcal{E}_4^{\mathrm{strat}}(H)$ away from $(1 - o(1))\binom{n}{7}$ at $k = 7$) immediately yields $\chi(D^n_7) = \Omega(n^{7/3}/\log^{7/3} n) \gg n^2$, settling `S0622` and `S0023` without needing any bound on $\mathrm{Ov}_3(H_{\mathrm{deep}})$ or on the $\binom{M}{3}$ low-dimension 3-cells.

## Evidence

Proved in `attacks/round31-argon/41-fixed-k7-superquadratic-dicke-reduction.md` (Section 5, Theorem 5.2).

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R16.md`): Gap. S3103 bounds $|\mathcal E\cap\Lambda_7|$; S3102 needs Hilbert $h_{\mathcal E}(7)$, which can be $\ge N$ when the first is 0. Closure-to-containment is missing. Rest of the reduction checks. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: Gap; one-line change of hypothesis to S3910 closes it, rest of proof checks; move no priority goal to S3911.
