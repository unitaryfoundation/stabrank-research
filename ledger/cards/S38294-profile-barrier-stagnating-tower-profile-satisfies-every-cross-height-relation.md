---
id: S38294
aliases: [S38294]
kind: theorem
title: profile barrier - the profile r*_1 = ceil(m/2), r*_j = ceil(m^(4/3+kappa)) + j ceil(m^(4/3-kappa/2)) satisfies monotonicity, submultiplicativity, product and merging bounds and the additive product descent at every height, yet violates TG' for every delta; cross-height numerics cannot prove TG'
status: deprecated
priority: high
date: 2026-11-23
round: attacks/round58-tower-growth
uses: [S0001, S0004, S0030, S37700, S36660, S38290]
assumes: []
concludes: []
related: [S38190, S38296, S38297, S38299, S37385, S38018]
proofs: [attacks/round58-tower-growth/02-tower-across-heights.md]
referees: []
superseded_by: S38471
tags: [W-state, tower, barrier, cross-height, product-descent]
lean:
statement_sha: deda8c6132434983
---

## Statement

Let $0<\kappa<\frac12$, $m\ge m_1(\kappa)$, $J_m=\lfloor m^{3\kappa/2}\rfloor$, and $r^*_0=1$, $r^*_1=\lceil m/2\rceil$, $r^*_j=\lceil m^{4/3+\kappa}\rceil+j\lceil m^{4/3-\kappa/2}\rceil$ for $2\le j\le J_m$ (write $r^*_j(m)$). Then for $0\le i,j$ with all indices at most $J_m$:
(P2) $r^*_{j+1}\ge r^*_j$ and $r^*_j(m)\le r^*_j(m')$ for $m\le m'$; (P3) $r^*_{i+j}\le r^*_ir^*_j$; (P4) $r^*_j\le\lceil m/2\rceil^j$; (P5) $r^*_{j+1}\ge r^*_j+\lfloor m/4\rfloor(k+1)$ with $k=k(m,r^*_j,r^*_{j+1})$ as in [[S37700]], and $r^*_{j+1}\ge(m^2r^*_j)^{2/5}$; (P6) $r^*_{j+1}-r^*_j\ge m^{4/3-\kappa/2}$ for $j\ge1$ and $r^*_1-r^*_0=\lceil m/2\rceil-1$; (P7) $r^*_{kj}(m)\le r^*_j(m^k)$; (P8) $r^*_2\ge m^{6/5}$.
Moreover $r^*_j\le2m^{4/3+\kappa}$ and $r^*_{j+\ell}\le(1+2\ell m^{-3\kappa/2})r^*_j$ for $2\le j<j+\ell\le J_m$.

## Description

The true $r_j=\chi(W_m^{\otimes j})$ satisfies (P2)-(P8) (monotonicity, tensor products, [[S0030]], the additive form of [[S37700]] that its proof gives, merging [[S38290]], [[S37385]]); so does $r^*$, which nevertheless stagnates: for every $\delta>0$ and large $m$ it violates TG$'$ ([[S38190]]) at every height in $[2,J_m)\supseteq[2,\frac{3\log_2m}{\log_2(1+\delta)}]$, and the multi-step form TG$''$ ([[S38297]]) and the polynomial-gain law PG ([[S38299]]) whenever $\theta<\frac{3\kappa}2$. Hence no argument combining these relations (including everything summed from (P5) across heights, [[S38296]]) proves TG$'$; a cross-height proof needs a new lower-bound inequality coupling two heights. Ratios need not be monotone in general: $\chi(T^{\otimes n})=1,2,2,3,4,6,6$ for $n\le6$.

Proof of (P5): with $K=r^*_{j+1}\ge r^*_j=g$, $\pi\le\frac m2-1$; if $k\ge1$ then $4kH^*_k\le\pi$ and $H^*_k>\Lambda(K)\ge12\sqrt{2K}$ (formula of [[S36660]]), so $\lfloor\frac m4\rfloor(k+1)<\frac m4+\frac{m^2}{543\sqrt K}$, which is $\le K-g$ at $j\ge2$ ($\sqrt K\ge m^{2/3+\kappa/2}$) and at $j=1$; at $j=0$, $k=0$. The rest is arithmetic for large $m$ (file §1.4).

## Evidence

`attacks/round58-tower-growth/02-tower-across-heights.md`, §1.4 (Theorem 1.4) and §2.

## History

- 2026-11-23 created in round 58 by line 02 (tower across heights).
- 2026-11-23 adopted into the ledger from round 58 (`attacks/round58-tower-growth/`); deprecated in favour of S38471 (referee).
