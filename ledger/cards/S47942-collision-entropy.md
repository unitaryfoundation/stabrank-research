---
id: S47942
aliases: [S47942]
kind: proposition
title: "Measured T controls lose at most the collision entropy of their residual phase"
status: proved
priority: normal
date: 2026-12-16
round: attacks/auto-S47922-two-sided
uses: [S0001, S0040, S47915, S47922, S47923, S47925]
assumes: []
concludes: []
related: [S47912, S47941]
proofs: [attacks/auto-S47922-two-sided/README.md, attacks/auto-S47922-two-sided/COLLISION.md, attacks/auto-S47922-two-sided/verify_collision.py]
referees: []
superseded_by:
tags: [approximate-rank, T-state, norm-based, partial-swap, planar-stability]
statement_sha: 31bd6d69d8f5c69b
---

## Statement

Under [[S47912]], let $G$ be a binary $r\times k$ matrix of rank $r$ as in [[S47915]]. Impose the stronger swap test
$
 \sum_{h\ne0}2^{4k L_x(u)/W_u-\lambda|G^{\mathsf T}h|}\le 2^{-\sigma k},
 \qquad W_u=2(u+\sqrt{1-u^2}),\qquad \lambda=4(1-\sqrt{1-u^2})/W_u
$
for fixed $x,u\in(0,1)$, $0<\lambda<1$ and $\sigma>0$. For any diagonal Clifford phase $C$ on $r$ bits define
$$
 f(h)=C(h)e^{3\pi i|G^{\mathsf T}h|/4},\qquad Z=\sum_s\left|2^{-r}\sum_h (-1)^{s\cdot h} f(h)\right|^4 .
$$
Along a family with uniform exponential slack take $\rho_{\rm eff}=\liminf_k (r+\log_2 Z)/k$. For any fixed $b$ in $(0,1)$, with outer parameter $x$ as in the test,
$$
 \liminf_k\frac{\log_2\chi_{1/2}(T^{\otimes 3k})}{3k}\ge
 \frac{(1-b)\rho_{\rm eff}/2-2L_x(b)}{3(1+b)} .
$$
Here $L_x(b)=1-xb-\sqrt{(1-x^2)(1-b^2)}$. For all multiples of a fixed length this gives the squared-fidelity bound at every length as in [[S47925]] ([[S0001]], [[S0040]]). No triple condition is needed.

## Description

NORM-BASED. Weight the Bell columns by the squared syndrome probabilities on sectors where the perturbation is small relative to the signal. At least one quarter of the collision mass survives. The two independent projections in [[S47922]] now have nonuniform errors. Weighting the product by the squared column masses costs at most a factor $4/Z$ in the leading error estimate. The original swap test is unchanged.

## Evidence

Sections 1–4 of COLLISION.md. The verifier checks the Walsh transform and good mass inequalities for 207 systematic generators with three phase choices. The comparison [[S47912]] remains an unchecked input.

## History

- 2026-12-16 proposed with a proof, awaiting independent review.
