---
id: S0309
aliases: [S0309]
kind: theorem
title: the layer constant: c*_k = lim chi(D^n_k)/C(n,k) exists and is the k-uniform hypergraph infimum; chi(D^n_k) >= c*_k C(n,k)
status: refereed
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301]
related: [S0036, S0064]
proofs: [writeup/series/06d_layer_constants.tex, "literature: Rodl 1985; Frankl and Rodl 1985 (near-perfect hypergraph packing)"]
referees: [attacks/round36-referee/referee-N44.md]
superseded_by:
tags: [Dicke, layer-constant, tiling]
lean: partial: Dicke.Layer.Hypergraph.dicke_tiling_le, Dicke.Layer.Hypergraph.dicke_packing_le, Dicke.Layer.Copy.stabRankP_edgeInd_image_eq, Dicke.Layer.Restrict.stabRankP_edgeRestrictMany_le, Dicke.Layer.Hypergraph.layer_card (the finite inequalities behind the limit: if the weight-k layer of n coordinates is the disjoint union of b copies of H and a leftover set R then chi(D^n_k) <= b chi(H) + |R|, a copy of H under a coordinate injection has exactly the rank of H, |E(K^(k)_n)| = C(n,k), and every coordinate restriction of an edge set has at most its rank; the near-perfect packing theorem, the existence of the limit, and the equality with the infimum are not formalized)
statement_sha: 2a72250c4e042e3e
---

## Statement

For every fixed $k\ge1$ the limit $\lim_{n\to\infty}\chi(D^n_k)/\binom nk$ exists and equals $c^*_k=\inf_{s\ge k}\chi(D^s_k)/\binom sk=\inf_H\chi(H)/|E(H)|$, the last infimum over all finite $k$-uniform hypergraphs $H$ with at least one edge. In particular $\chi(D^n_k)\ge c^*_k\binom nk$ for every $n\ge k$, and $c^*_k=0$ if and only if $|E(H)|/\chi(H)$ is unbounded.

## Description

Note 6d, Theorem 1 (the $k=2$ case is Note 6, Theorem 1, normalized by $n^2$). Lower bound by averaging: restricting $D^n_k$ to a random $s$-subset gives $\chi(D^n_k)\ge$ (fraction of edges covered) and the infimum passes to every $n$. Upper bound by the near-perfect packing theorem: edge-disjoint copies of a tile $H$ cover all but $\epsilon\binom nk$ edges, each copy costs $\chi(H)$, the leftovers cost one point mass each. So a superquadratic bound at $k=2$ is a bound on the efficiency of every graph tile, and [[S0338]] ($c^*_2>0$) is the second-layer form of the open problem. Farrokh's [[S0036]] is the same constant as a $\limsup$ under the Dicke draft's convention, tainted there by [[S0034]]; this card does not depend on it.

## Evidence

`writeup/series/06d_layer_constants.tex` (Theorem 1), `writeup/series/06_second_layer.tex` (Theorem 1).

## History

- 2026-10-02 card created from Notes 6 and 6d of the Dicke series.
- 2026-10-05 `lean:` field added (partial): the finite tiling and packing inequalities and slice monotonicity for hypergraph ranks, `lean/Dicke/Layer/Hypergraph.lean` and `lean/Dicke/Layer/Restrict.lean`; the limit stays prose.
- 2026-10-05 `lean:` field extended: the copy equality chi(phi(H)) = chi(H), `lean/Dicke/Layer/Copy.lean`, and the layer count C(n,k).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N44.md`): Correct. Note 6d's sandwich of limsup, $\inf_H$, $\inf_s$, liminf is complete; packing theorem for general $H$ holds (regular auxiliary hypergraph, small codegree). |
