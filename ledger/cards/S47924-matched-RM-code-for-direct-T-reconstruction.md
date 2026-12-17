---
id: S47924
aliases: [S47924]
kind: lemma
title: "A matched RM(2,7) subcode meets the triple condition with moment exponent 0.20665 at lambda = 578/1279"
status: proved
priority: normal
date: 2026-12-15
round: attacks/auto-S47922-two-sided
uses: []
assumes: []
concludes: []
related: [S41808, S41813, S41814, S41816, S47922, S47923]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/verify.py]
referees: []
superseded_by:
tags: [T-state, code, partial-swap, Reed-Muller]
statement_sha: f72640e3d66681b1
---

## Statement

Let $\lambda=578/1279$, $I_*=0.20665$, and fix $0<\rho<I_*$. For all sufficiently large multiples $k$ of $120$ there exists $D\le\mathbb F_2^k$ of dimension $r=\lfloor\rho k\rfloor$ such that $\sum_i z_i z'_i z''_i=0$ in $\mathbb F_2$ for all $z,z',z''\in D$, including repetitions, and
$$
 \sum_{z\in D\setminus\{0\}}2^{-\lambda|z|}\le 2^{-(I_*-\rho)k+O(\log k)} .
$$

## Description

Mark eight random coordinates in each block, pair all marked coordinates, impose equality within each pair and delete the marked coordinates. Averaging over marks as well as pairs avoids a rank condition on the marked columns. A uniform linear map into the resulting code gives the final subspace. The argument includes its own count of quadratic evaluations.

## Evidence

Section 7 of the proof and the rational Bernstein coefficient check in verify.py.

## History

- 2026-12-15 proposed with a proof, awaiting independent review.
