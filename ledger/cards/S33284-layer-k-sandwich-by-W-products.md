---
id: S33284
aliases: [S33284]
kind: theorem
title: layer-k sandwich by W products - (k!/k^k) c^(k) <= c*_k <= c^(k); c*_3 > 0 iff chi(W_a (x) W_b (x) W_c) = Omega(abc)
status: refereed
priority: archived
date: 2026-11-21
round: attacks/round52-first-rungs
uses: [S0004, S0301, S0309, S3796]
related: [S0320, S0351, S0339, S33306]
proofs: [attacks/round52-first-rungs/15-layer-amplification.md]
referees: [attacks/round52-first-rungs/25-referee-15.md]
superseded_by:
tags: [Dicke, layer-constant, W-product, third-layer]
lean:
statement_sha: c27538bb98423dd3
---

## Statement

For $k\ge1$ let $c^{(k)}=\inf_{a_1,\dots,a_k\ge1}\chi(W_{a_1}\otimes\dots\otimes W_{a_k})/(a_1\cdots a_k)$. Then $\frac{k!}{k^k}c^{(k)}\le c^*_k\le c^{(k)}$. In particular $c^*_3>0$ if and only if there is $c>0$ with $\chi(W_a\otimes W_b\otimes W_c)\ge c\,abc$ for all $a,b,c\ge1$.

## Description

The layer-$k$ form of the sandwich $c^{**}/4\le c^*\le c^{**}/2$ of [[S0320]] (at $k=2$, $c^*=c^*_2/2$ and $c^{**}=c^{(2)}$). Upper bound: up to coordinate order, $W_{a_1}\otimes\dots\otimes W_{a_k}$ is the edge indicator of the complete $k$-partite $k$-graph with $\prod a_i$ edges, and $c^*_k$ is the infimum of $\chi(H)/|E(H)|$ over $k$-graphs ([[S0309]]). Lower bound: $\chi(D^{km}_k)\ge\chi(W_m^{\otimes k})\ge c^{(k)}m^k$ ([[S0348]]); divide by $\binom{km}k\sim(km)^k/k!$ and use that the limit defining $c^*_k$ exists ([[S0309]]).

So the cubic conjecture [[S0351]] is a multiplicativity statement for three copies of the $W$ state, as [[S0338]] is for two ([[S0339]]). It implies the product law MW(1) ([[S33306]]).

## Evidence

`attacks/round52-first-rungs/15-layer-amplification.md`, Section 1.2 (Theorem 1.2).

## History

- 2026-11-21 created in round 52 by line 15.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/25-referee-15.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
