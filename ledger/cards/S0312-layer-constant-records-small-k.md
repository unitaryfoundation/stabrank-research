---
id: S0312
aliases: [S0312]
kind: theorem
title: c*_1 = 1/2, c*_2 <= 3/16, c*_3 <= 1/12, c*_4 <= 9/256, c*_5 <= 1/64, c*_6 <= 27/4096
status: refereed
priority: archived
date: 2026-10-02
round: attacks/dicke-program
uses: [S0001, S0004, S0301, S0309, S0310, S0030]
related: []
proofs: [writeup/series/06d_layer_constants.tex, writeup/series/06_second_layer.tex]
referees: [attacks/round36-referee/referee-N47.md]
superseded_by:
tags: [Dicke, layer-constant, upper-bound, tiling]
lean: partial: Dicke.Layer.Tile16.tile16_stabRankP_eq_three, Dicke.Layer.Tile16.tile16Edges_card, Dicke.Layer.Tile36.tile36_stabRankP_eq_three, Dicke.Layer.Tile36.tile36Edges_card, Dicke.Layer.Records.tile_4_stabRankP_le, Dicke.Layer.Records.tile4Edges_card, Dicke.Layer.Records.tile_5_stabRankP_le, Dicke.Layer.Records.tile5Edges_card, Dicke.Layer.Records.tile_6_stabRankP_le, Dicke.Layer.Records.tile6Edges_card, Dicke.W.Pairing.w_theorem (the finite statements behind every value: the sixteen-edge tile has rank exactly 3 and the thirty-six-edge tile rank exactly 3, each by its explicit three-term decomposition checked by the kernel and a slice lower bound; the k = 4, 5, 6 records tile16 * tile16, tile16 * tile36, tile16 * tile16 * tile16 are 4-, 5-, 6-uniform with 256, 576, 4096 edges and rank at most 9, 9, 27 by the product inequality; and chi(W_n) = ceil(n/2); the passage to c*_k through the limit of S0309 is not formalized)
statement_sha: d056495936e893b9
---

## Statement

$c^*_1=1/2$, $c^*_2\le3/16$ (equivalently $c^*\le3/32$), $c^*_3\le1/12$, $c^*_4\le9/256$, $c^*_5\le1/64$, $c^*_6\le27/4096$. The $k=2$ bound is the sixteen-edge tile $G=K_6$ plus a pendant edge with $\chi(G)=3$; the $k=3$ bound is the thirty-six-edge tile $K^{(3)}_7$ plus one edge through an eighth vertex with rank $3$: with $A=\{x\in\mathbb F_2^8:x_8=0,|x|\text{ odd}\}$ and $f=e_1+e_2+e_8$, $\mathbf 1_{E(K^{(3)}_7)}+|f\rangle=\frac12\mathbf 1_A-\frac12(-1)^{\binom{|x|}2}\mathbf 1_A+(|f\rangle-|1^70\rangle)$.

## Description

Note 6d, Theorem 3, and Note 6, Theorem 2. $c^*_1=1/2$ is the $W$ theorem ([[S0030]]). The two tiles are two-term parity-class identities plus a correction; $k=4,5,6$ are products of tiles by submultiplicativity ([[S0310]]). Note 6g, Theorem 2 (not carded) shows these are the best bounds available from the known ingredients for $k\le6$, and that from $k=7$ on a single spanning atom ($s\equiv1$ mod $4$, $\bar S(s)=6\times3^{(s-5)/4}$) is better, with rate tending to $1.6617$. Identities checked in exact arithmetic (`pipelines/merge_checks/tiles.py`).

## Evidence

`writeup/series/06d_layer_constants.tex` (Theorem 3), `writeup/series/06_second_layer.tex` (Theorem 2), `writeup/series/06g_layer_constants_more.tex` (Theorem 2, Table 1); tile records `attacks/dicke-program/proofs/tile_hit_ctrl_G16=K6+pend.json`, `attacks/dicke-program/proofs/tile_hit_ctrl_T36=K7^3+f.json`; best-bound table `attacks/dicke-program/proofs/spanning_vetting/best_bound_bk.json`.

## History

- 2026-10-02 card created from Notes 6 and 6d of the Dicke series.
- 2026-10-05 `lean:` field added (partial): the two tiles as witnesses, `lean/Dicke/Layer/Tile16.lean` and `lean/Dicke/Layer/Tile36.lean` (rank exactly 3 each, edge counts 16 and 36, axioms audited in `lean/Dicke/Layer/Audit.lean`).
- 2026-10-05 `lean:` field extended: the k = 4, 5, 6 records as joins of the tiles, `lean/Dicke/Layer/Records.lean` (edge counts and rank bounds, through the product inequality of `lean/Dicke/Layer/Product.lean`).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N47.md`): Correct. Both tile identities recomputed weight by weight; edge counts 16, 36; ranks 3 by slices to $W_6$, $D^7_3$; the three products are right. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
