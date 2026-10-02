---
id: S0185
aliases: [S0185]
kind: proposition
title: depth of optimal decompositions of W_n: lossless restriction for even n, e_max(W_n) <= e_max(W_{n-2}) + 2, and <= 2 for n <= 6
status: proved
priority: normal
date: 2026-10-02
round: attacks/round25-exchange
uses: [S0001, S0004, S0030, S0041, S0100, S0110, S0183]
related: [S0186, S0057, S0056]
proofs: [attacks/round25-exchange/05-small-rank-ground-truth.md]
referees: []
superseded_by:
tags: [W-state, exact, 2-adic, exchange]
statement_sha: 6fed904e37f80db9
---

## Statement

Let $e_{\max}(W_n)$ be the largest 2-adic depth of a rank-attaining decomposition of $W_n=\mathbf 1_{E_n}$ and $e^{\min}(W_n)$ the least. Then: (i) $e^{\min}(W_n)=0$ (pairs $\mathbf 1_{\{e_{2k-1},e_{2k}\}}$) and rank-attaining decompositions of depth exactly $2$ exist for $n\ge3$ (a block $W_4=\frac12\mathbf 1_{O_4}+\frac12(-1)^{e_2}\mathbf 1_{O_4}$); (ii) for even $n$ no piece of a rank-attaining decomposition lies inside a coordinate hyperplane $\{x_i=1\}$, the restriction to $\{x_i=0\}$ is a rank-attaining decomposition of $W_{n-1}$ with the same coefficients, and $e_{\max}(W_n)\le e_{\max}(W_{n-1})$; (iii) for odd $n$ at most one piece lies inside $\{x_i=1\}$, and if one does the other coefficients are those of a rank-attaining decomposition of $W_{n-1}$; (iv) $e_{\max}(W_n)\le e_{\max}(W_{n-2})+2$ for all $n$, hence $e_{\max}(W_n)\le n$; (v) $e_{\max}(W_n)\le2$ for $n\le6$.

## Description

Ground truth for [[S0056]]/[[S0057]] on the one family whose rank is known exactly ([[S0030]]). (ii),(iii) are counting of restricted pieces ($Z$-restrictions keep coefficients); (iv) is the $X$-projection of round 3 (Lemma A/B) with the projection factors of route 06, lossy by $2$ because the projected target carries a factor $\frac12$; (v) uses [[S0183]] and the fact that the exceptional rank-3 configurations need $E_n$ to be a level set of a quadratic on a flat of dimension $\ge n-2$, which the sizes of such level sets exclude. The conjecture that $2$ is the bound for all $n$ is [[S0186]].

## Evidence

`attacks/round25-exchange/05-small-rank-ground-truth.md` section 4 (4.1, Props 4.2-4.4).

## History

- 2026-10-02 created in round 25 by agent 05.
