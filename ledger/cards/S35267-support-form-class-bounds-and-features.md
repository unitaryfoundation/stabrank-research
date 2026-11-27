---
id: S35267
aliases: [S35267]
kind: proposition
title: class bounds for weight-k support vectors - bounded dimension, junk budget, bounded degree, bounded E-components and (NORM-BASED) bounded coefficient mass are linear; a construction with support K^(3/2) needs degree sqrt(K)/6, E-components K^(1/4)/20 and terms of dimension K^(1/6)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S34733, S35470, S35261, S35262]
assumes: []
concludes: []
related: [S35211, S34731, S35263, S35266]
proofs: [attacks/round53-pg/02-support-rank-adversary.md]
referees: [attacks/round53-pg/08-referee-02.md]
superseded_by:
tags: [support-rank, restricted-class, junk, NORM-BASED, third-layer]
lean:
statement_sha: 23e895dd6786a6da
---

## Statement

Let $g=\sum_{t\le K}a_ts_t\ne0$ be supported on $\{|x|=k\}$, with the $s_t$ normalised stabilizer states (parity parts) of support dimension $d_t$, and $\mu=\min_{x\in\operatorname{supp}g}|g(x)|$. Then: (a) if all $d_t\le d$, $|\operatorname{supp}g|\le K\sum_{j\le k}\binom dj$; (b) for $k=3$ and $B=\sum_t|\operatorname{supp}s_t\cap E_n|$, $|\operatorname{supp}g|\le\frac K6(\log_2(1+B/K)+6)^3$; (c) $|\operatorname{supp}g|\,\mu\le C_k\sum_t|a_t|$ with $C_k=\sup_{d\ge0}2^{-d/2}\sum_{j\le k}\binom dj$ ($C_2=2\sqrt2$, $C_3=\frac{93}{16}$), hence $|\operatorname{supp}g|\le C_k^2M K$ whenever $\sum_t|a_t|^2\le M|\operatorname{supp}g|\mu^2$. Consequently, for $k=3$, $|\operatorname{supp}g|\ge K^{3/2}$ and $K$ large force: some $d_t\ge(6\sqrt K)^{1/3}-1$, $B/K\ge2^{(6\sqrt K)^{1/3}-6}-1$, maximum degree $\ge\sqrt K/6$, an $E$-component of $\ge K^{1/4}/20$ terms, and $\sum_t|a_t|^2\ge\sqrt K\,|\operatorname{supp}g|\mu^2/34$.

## Description

(a) a $d$-flat has at most $\sum_{j\le k}\binom dj$ points of weight $k$ (bijective projection onto $d$ coordinates). (b) is the proof of [[S34733]] verbatim (it only uses that every support point lies in a term support). (c) is NORM-BASED: $\mu\le\sum_{t:x\in A_t}|a_t|2^{-d_t/2}$, sum over the support and use (a) termwise, then Cauchy-Schwarz $(\sum|a_t|)^2\le K\sum|a_t|^2$; it is the support form of the extent bound and does not touch the known constructions (their sieve pairs carry normalised coefficients of order $2^{n/2}$). The degree and component items are [[S35261]](a) and [[S35262]]. The catalogue families of [[S35266]] are packings of one tile, whose $E$-components lie inside a tile, so they are linear by [[S35262]].

Products: $\chi(W_{a_1}\otimes\cdots\otimes W_{a_k})\ge\max_i\lceil a_i/2\rceil$ gives only $|\operatorname{supp}|\le(2K)^k$; linearity of products at $k=2$ is [[S0339]]/[[S0338]].

## Evidence

`attacks/round53-pg/02-support-rank-adversary.md`, Sections 1.7 and 1.8.

## History

- 2026-11-22 created in round 53 by line 02.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/08-referee-02.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
