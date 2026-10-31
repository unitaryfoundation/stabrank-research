---
id: S1643
aliases: [S1643]
kind: theorem
title: Young-weighted coverage of the layer - sum_l sigma_l D_(k-1)(d_l) >= N/(k/2+1+1/k); pieces with sigma = O(1) need dimension n^(1-1/(k-1)-eps) to beat n^(2+eps)
status: refereed
priority: normal
date: 2026-10-10
round: attacks/round30-structure
uses: [S0040, S0041, S1640, S4171]
related: [S1641, S1644, S0621, S0144]
proofs: [attacks/round30-structure/02-flat-layer-stability.md]
referees: [attacks/round30-structure/09-referee-02.md, attacks/round36-referee/referee-N41.md]
superseded_by:
tags: [Dicke, capture, class-theorem, geometry, symmetry]
statement_sha: 16afa1cfed0f1244
---

## Statement

Let $A_1,\dots,A_M\subseteq\mathbb F_2^n$ be flats, $d_l=\dim A_l$, $\sigma_l=\sigma(A_l)$ ([[S1640]]), and $Y\subseteq\Lambda_k$ a set each point of which lies in at least $\mu$ of the $A_l$. Then
$$\mu|Y|\ \le\ \sum_{l\le M}\Big(1+\big(\tfrac k2+\tfrac1k\big)\sigma_l\Big)D_{k-1}(d_l)\ \le\ \big(\tfrac k2+1+\tfrac1k\big)\sum_{l\le M}\sigma_lD_{k-1}(d_l).$$
Consequently: (a) the pieces of every exact decomposition of $\mathbf 1_{\Lambda_k}$ satisfy $\sum_l\sigma_lD_{k-1}(d_l)\ge N/(\frac k2+1+\frac1k)$; (b) if every piece of an exact decomposition, or of a $\delta$-approximant of $D^n_k$ ([[S0040]]), has $\sigma(A_l)\le\sigma$ and $\dim A_l\le d$, then $M\ge(1-\delta^2)N/\big((\frac k2+1+\frac1k)\sigma D_{k-1}(d)\big)$; (c) if an exact decomposition has $M\le n^{2+\epsilon}$ pieces, the pieces with $\sigma_lD_{k-1}(d_l)\ge N/((k+2+\frac2k)M)$ cover at least $N/2$ layer points.

## Description

Theorem 3.1 of the route file: double counting with [[S1640]](b) (for $d_l<k$ use $|A_l\cap\Lambda_k|\le2^{d_l}=D_{k-1}(d_l)$), and for approximants $\mathrm{cap}\le N^{-1}|\Lambda_k\cap\bigcup_lA_l|$ ([[S0065]] Cor 2.2). (b) is a new restricted class: with $\sigma=O(1)$, $M=\Omega_k(n^k/d^{k-1})$, superquadratic for $d\le n^{1-1/(k-1)-\epsilon}$, against $d\le n^{1-2/k-\epsilon}$ for unrestricted pieces ([[S0065]]); at $k=3$ from $n^{1/3}$ to $n^{1/2}$, at $k=5$ from $n^{3/5}$ to $n^{3/4}$; nothing at $k=2$. (c) is the dichotomy for cheap decompositions: half of the layer is covered by pieces with $\sigma_ld_l^{\,k-1}\ge c_kn^{k-2-\epsilon}$, i.e. large or Young-symmetric ones. Use $\mu=2$ on any set known to be covered evenly ([[S0144]] at points with $m(x)<0$); note that "most layer points have $m(y)<0$" is not a proved statement ([[S0621]] is about $\nu_T$, a property of the whole off-$U$ system). Caveat as for [[S0065]]: restricted classes do not transfer to $T$.

## Evidence

Route file Section 3, Theorem 3.1.

## History

- 2026-10-10 created in round 30 by route 02.
- 2026-10-10 refereed Correct by round 30 route 09 (`attacks/round30-structure/09-referee-02.md`): double count, (a) to (c), the exponent $1-\frac1{k-1}$ and the restricted-class caveat checked. (b) uses the first inequality $\mathrm{cap}\le N^{-1}|\Lambda_k\cap\bigcup A_l|$ of `attacks/round23-capture/04-fourier.md` Cor 2.2, proved there though S0065's Statement records only the second form; (c) holds for every $M$. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N41.md`): Correct. Double count with S1640(b), re-derived through information sets and the Johnson step; the $d<k$ case, (a), (b) with the cap bound of 04-fourier Cor 2.2, and (c) for every $M$ all check. |
- 2026-10-30 The first inequality of Cor 2.2, now sealed in S4171(2); attacks/round36-referee/Y1-report.md.
