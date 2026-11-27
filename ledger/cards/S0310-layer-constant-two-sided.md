---
id: S0310
aliases: [S0310]
kind: theorem
title: ceil((n-k+1)/2) <= chi(D^n_k) <= (c*_k + o(1)) C(n,k); c*_(k1+k2) <= c*_k1 c*_k2; c*_k <= 2^(-1.2716 k + O(log k))
status: refereed
priority: archived
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0309, S0311, S0333]
related: [S0334]
proofs: [writeup/series/06d_layer_constants.tex]
referees: [attacks/round36-referee/referee-N47.md]
superseded_by:
tags: [Dicke, layer-constant, upper-bound]
lean: partial: Dicke.W.Lower.dicke_linear_lower, Dicke.Layer.Product.stabRankP_edgeJoin_le, Dicke.Layer.Product.edgeJoin_card, Dicke.Layer.Hypergraph.layer_card (the lower bound ceil((n-k+1)/2) <= chi(D^n_k), and the finite product inequality behind c*_(k1+k2) <= c*_k1 c*_k2: the join H1 * H2 on disjoint vertex sets has chi(H1 * H2) <= chi(H1) chi(H2) and |E(H1 * H2)| = |E(H1)| |E(H2)|, and |E(K^(k)_n)| = C(n,k); the upper bound (c*_k + o(1)) C(n,k), the limit, and the decay bound are not formalized)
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
- 2026-10-05 `lean:` field added (partial): the linear lower bound and the finite product inequality for hypergraph ranks, `lean/Dicke/W/Lower.lean` and `lean/Dicke/Layer/Product.lean`; the asymptotic parts stay prose.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N47.md`): Minor. Every clause proved, but Note 6d proves only $\le$ in $\min=2^{-\gamma k+O(\log k)}$. The other direction is one line: $\binom sk\le2^{sH(k/s)}$ and $g\le\gamma$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
