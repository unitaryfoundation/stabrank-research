---
id: S35120
aliases: [S35120]
kind: computation
title: c*_2 <= 19/120 - stars of K_8 minus a perfect matching, 8 sieve pairs and a chain of three planes, 120 edges with 19 terms
status: refereed
priority: archived
date: 2026-11-22
round: attacks/round52-first-rungs
uses: [S0001, S0004, S0309]
related: [S0312, S0064, S34761, S34132, S35121, S35122]
proofs: [attacks/round52-first-rungs/numerics/NC4-third-layer-upper.md, attacks/round52-first-rungs/numerics/nc4_records/k2_K8minusM_chain.json, attacks/round52-first-rungs/numerics/nc4_verify.py]
referees: [attacks/round52-first-rungs/numerics/NC4-referee.md]
superseded_by:
tags: [Dicke, layer-constant, upper-bound, tiling, computation]
lean:
statement_sha: b893f453b172e841
---

## Statement

Let $\Gamma=K_8-M$ ($M$ a perfect matching), take the 24 edges of $\Gamma$ as coordinates and let $H$ be the graph on them whose edges are the pairs of $\Gamma$-edges sharing an endpoint. Then $|H|=120$ and $\chi(\mathbf 1_H)\le19$. Hence $c^*_2\le\frac{19}{120}$; also $c^*_2\le\frac16$ from two disjoint copies of $K_6$ (30 edges, 5 terms).

## Description

Each vertex star $B_v$ (six coordinates) carries the sieve pair $\frac12\mathbf 1_{P}-\frac12 i^{|x|}\mathbf 1_{P}$, $P$ the even vectors inside $B_v$, which equals $\mathbf 1_{\binom{B_v}2}+|\mathbf 1_{B_v}\rangle$ (weights 2 and 6 are the only ones $\equiv2$ mod 4 inside a 6-set). Stars meet in at most one coordinate, so the 8 cliques are edge-disjoint. The 8 junk points sum to 0, and three planes $\{j_1,j_2,j_3,\ell_1\}$, $\{j_4,j_5,\ell_1,\ell_2\}$, $\{j_6,j_7,j_8,\ell_2\}$ with $\pm1$ values remove them, the links cancelling. 16 + 3 = 19 terms. By the packing theorem S0309 this improves the ledger record $c^*_2\le\frac3{16}$ (S0312).

Novelty: new to the ledger, not to the project. Round 21 (September 2026, files outside this repository) recorded exactly this tile, $L(K_{2,2,2,2})$ (and $K_{2,2,2,2}=K_8-M$) with 120 edges and 19 terms: 8 $K_6$ sieve pairs plus a rank-3 junk cleaner. It was stated there as $c^*\le\frac{19}{240}$ in the per-$n^2$ normalisation, i.e. $c^*_2\le\frac{19}{120}$ here. Round 21 also had the two-$K_6$ tile, $\frac1{12}$ per $n^2$. The round-21 value is quoted, uncarded, in `attacks/round48-ideas/18-fidelity-rank.md` and `attacks/round51-restriction/` (`02-layer2-test.md`, `05-symmetric-class.md`, `596-ratio.md`). What round 52 adds is the card, the saved exact record and the independent checks. It is the $k=2$ analogue of the hexad tile S34761, with a chain of three planes instead of two (a zero-sum hexad of 6-set junk points is impossible for 6-sets meeting in at most one point). Products with S0310 are S35121; optimality among star tiles is S35122.

## Evidence

`numerics/NC4-third-layer-upper.md` Section 2.1. Record `numerics/nc4_records/k2_K8minusM_chain.json` (19 compact terms), built and checked exactly by `uv run --with numpy python -u scripts/run_capped.py --gib 2 --floor 10 attacks/round52-first-rungs/numerics/nc4_tiles.py build`, re-checked by the stand-alone `nc4_verify.py` (Gaussian rationals at every point of the union of supports; output VALID tile, $r/|H|=19/120$). Same for `k2_two_K6.json` ($\frac16$).

## History

- 2026-11-22 created in round 52 by numerics task NC4.
- 2026-11-22 referee NC4R (`attacks/round52-first-rungs/numerics/NC4-referee.md`): Correct with fixes. The identity was rebuilt from the description and checked by an independent exact verifier (`numerics/nc4r_check.py`, `nc4r_core.py`). The check was sparse on the union of supports, which is complete, and also pointwise at all $2^{24}$ points. The record's $H$ is confirmed to be $L(K_8-M)$ with 120 edges. Description fixed: the tile is new to the ledger but was found in round 21 (September 2026, outside this repository) as $\frac{19}{240}$ per $n^2$. Statement unchanged.
- 2026-11-22 adopted into the ledger from round 52 (`attacks/round52-first-rungs/`). refereed by attacks/round52-first-rungs/numerics/NC4-referee.md (fixes listed there).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
