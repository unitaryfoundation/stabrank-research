---
id: S35500
aliases: [S35500]
kind: theorem
title: block dimension reach - fixing k-1 blocks to weight-one patterns, every decomposition of a weight-k vector has |H| <= (2 k^k / k!) sum_s ((d_s + k - 1)/(k - 1))^(k-1)
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round53-pg
uses: [S0001, S0030, S33171]
assumes: []
concludes: []
related: [S33286, S34733, S35355, S32800, S32898, S35501, S35502]
proofs: [attacks/round53-pg/09-superlinear-third-layer.md]
referees: [attacks/round53-pg/11-referee-09.md]
superseded_by:
tags: [Dicke, third-layer, second-layer, support-rank, dimension, lower-bound]
lean:
statement_sha: 16877c3e069ffcd3
---

## Statement

Let $g\in\mathbb C^{2^n}$ be nonzero and supported on $\Lambda_k=\{x:|x|=k\}$, $k\ge2$, with support hypergraph $H=\{\mathrm{supp}\,x:g(x)\ne0\}$, and let $g=\sum_{s\in T}c_ss$ with $T$ a finite set of stabilizer states, $A_s$ the support of $s$ (an affine subspace) and $d_s=\dim A_s$. For disjoint coordinate blocks $B_1,\dots,B_r$ and an affine subspace $A$ let $P_r(A)$ be the number of tuples $(i_1,\dots,i_r)\in B_1\times\dots\times B_r$ such that $A$ contains a point $x$ with $x|_{B_b}=e_{i_b}$ for every $b$. Then:
(a) $P_r(A)\le\big(\frac{\dim A+r}r\big)^r$, with equality when $A=\{x:x|_{B_b}\text{ has odd weight for all }b,\ x=0\text{ elsewhere}\}$ and all $|B_b|$ are equal;
(b) for every ordered partition $[n]=B_1\sqcup\dots\sqcup B_k$, $\sum_{\iota\in B_1\times\dots\times B_{k-1}}\big\lceil\frac12\mathrm{codeg}_{B_k}(\iota)\big\rceil\le\sum_{s\in T}P_{k-1}(A_s)$, where $\mathrm{codeg}_{B_k}(i_1,\dots,i_{k-1})=\#\{l\in B_k:\{i_1,\dots,i_{k-1},l\}\in H\}$;
(c) $|H|\le\frac{2k^k}{k!}\sum_{s\in T}\big(\frac{d_s+k-1}{k-1}\big)^{k-1}$; in particular $|H|\le4\sum_s(d_s+1)$ for $k=2$ and $|H|\le\frac94\sum_s(d_s+2)^2$ for $k=3$.

## Description

The link (reach) mechanism with whole blocks fixed to basis points instead of one coordinate fixed to $1$. Fixing $B_1,\dots,B_{k-1}$ to $e_{i_1},\dots,e_{i_{k-1}}$ sends $g$ to a weighted W state on $B_k$, whose rank is at least half its support ([[S0030]], weighted form [[S33171]]), and kills every term that does not realise the pattern; a flat of dimension $d$ realises at most $((d+r)/r)^r$ patterns of $r$ blocks (weight-one vectors are affinely independent; induct over the fibres of the projection and use AM-GM). Averaging over uniformly random colourings ($k!/k^k$ of the edges are rainbow) gives (c).

Compared with covering ($|H|\le\sum_s\binom{d_s}{\le k}$, as in [[S34733]]) it saves one power of the dimension at every layer, by spending the one exact rung (the W law) on the last block. Activity, the parameter of [[S33286]](c) and of the activity form S35355, is not controlled by junk (one heavy junk point makes a line active on all coordinates); dimension is (S35501). Consequences for Dicke states: every decomposition of $\delta_{n,2}$ has $\sum_s(d_s+1)\ge\lfloor\frac n2\rfloor\lceil\frac12\lceil\frac n2\rceil\rceil$, every decomposition of $\delta_{n,3}$ has $\sum_s(d_s+2)^2\ge2\lfloor\frac n3\rfloor^3$; so decompositions with $O(n)$ terms have average (layer 2), resp. root-mean-square (layer 3), term dimension $\Omega(n)$. In (b) one may also bound $P_r(A)\le\prod_b|\mathrm{act}(A)\cap B_b|$.

Duplicate check: the $k=2$ case is the global form of the $L$-bra and row counting on thin cells in round 52 ([[S32800]], [[S32898]]).

## Evidence

`attacks/round53-pg/09-superlinear-third-layer.md`, Section 1.2 (Lemma 1.1, Theorem 1.2, Corollary 1.3).

## History

- 2026-11-22 created in round 53 by line 09.
- 2026-11-23 adopted into the ledger from round 53 (`attacks/round53-pg/`); refereed by attacks/round53-pg/11-referee-09.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
