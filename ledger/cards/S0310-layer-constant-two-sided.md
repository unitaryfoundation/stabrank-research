---
id: S0310
aliases: [S0310]
kind: theorem
title: ceil((n-k+1)/2) <= chi(D^n_k) <= (c*_k + o(1)) C(n,k); c*_(k1+k2) <= c*_k1 c*_k2; c*_k <= 2^(-1.2716 k + O(log k))
status: proved
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0309, S0311, S0333]
related: [S0334]
proofs: [writeup/series/06d_layer_constants.tex]
referees: []
superseded_by:
tags: [Dicke, layer-constant, upper-bound]
statement_sha: d39ba41cf8620b7c
---

## Statement

For every fixed $k\ge1$ and $n\ge k$: $\lceil(n-k+1)/2\rceil\le\chi(D^n_k)\le(c^*_k+o(1))\binom nk$ as $n\to\infty$, the right side asymptotically exact. Moreover $c^*_k\le\min_{s\ge k,\,6\mid s}2^{s/2}/\binom sk=2^{-\gamma k+O(\log k)}$ with $\gamma=\log_2(2+\sqrt2)-\frac12=1.2716\ldots$, and $c^*_{k_1+k_2}\le c^*_{k_1}c^*_{k_2}$ for all $k_1,k_2\ge1$.

## Description

Note 6d, Theorem 2. The upper bound is [[S0309]]; the exponential decay uses the spanning bound $S(6)=8$ ([[S0333]]) as a tile; submultiplicativity by the product of hypergraphs on disjoint vertex sets. The decay exponent is improved to $1.4774$ by [[S0332]] and to $1.6617$ by [[S0334]]; the general question is [[S0313]].

## Evidence

`writeup/series/06d_layer_constants.tex` (Theorem 2).

## History

- 2026-10-02 card created from Note 6d of the Dicke series.
