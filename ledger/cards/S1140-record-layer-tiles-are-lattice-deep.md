---
id: S1140
aliases: [S1140]
kind: theorem
title: the record tiles of S0312 at layers 4, 5, 6 are lattice-deep - e_min = 4, 4, 6 (tile spans G16, G36 rigid with e_min 2)
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0100, S0101, S0120, S0123, S0124, S0312]
related: [S0125, S0371, S0725, S0726, S0727, S0320, S0319]
proofs: [attacks/round29-depth/27-cheap-deep-layers.md, scripts/r29_27_tiles.py]
referees: [attacks/round29-depth/33-referee-27.md]
superseded_by:
tags: [Dicke, layer-constant, 2-adic, exchange, tiling, computation]
lean:
statement_sha: b00abe8725647bc1
---

## Statement

Let $G_{16}=K_6+$pendant edge (on 7 vertices) and $G_{36}=K^{(3)}_7+$one edge (on 8 vertices) with their three-term decompositions of [[S0312]], and let $V_{16},V_{36}$ be the spans of the three terms. Then $V_{16}$ and $V_{36}$ are rigid with exponents $[0,0,2]$ and $e^{\min}=2$. The span of the nine product terms of $\mathbf 1_{E(G_{16})}\otimes\mathbf 1_{E(G_{16})}$ (layer $4$, $14$ qubits, $256$ edges) and of $\mathbf 1_{E(G_{16})}\otimes\mathbf 1_{E(G_{36})}$ (layer $5$, $15$ qubits, $576$ edges) has $|\Sigma|=9$, exponents $[0^4,2^4,4]$, $a_{\max}=4$ and $e^{\min}(V,t)=4$; the span of the $27$ terms of $\mathbf 1_{E(G_{16})}^{\otimes3}$ (layer $6$) has $e^{\min}(V,t)=6$.

## Description

The records $c^*_4\le9/256$, $c^*_5\le1/64$, $c^*_6\le27/4096$ come from tiles whose decompositions are lattice-deep (depth $2\lfloor k/2\rfloor$). The known small shallow witnesses at those layers are more expensive per edge (e.g. $D^8_4$, depth $2$ by [[S0725]]: $3/70>9/256$). The depth is product depth: each factor is a rigid depth-$2$ sieve-pair tile, and tensoring adds exponents ([[S0124]]), the sieve-tower mechanism of [[S0125]] at the level of layers. So the round-29 question "does the layer's depth stay at $0$ or $2$" ([[S0726]], [[S0727]]) has the answer no for the best known tiles at $k\ge4$; it says nothing about the whole tiled decomposition of $\mathbf 1_{\Lambda_k}$, whose span was not computed. At $k=2$ the analogous product $W_a\otimes W_b$ has depth-$0$ factors.

## Evidence

- Route file Section 1 (Computed 1.1, Proved 1.2).
- `uv run --with numpy python scripts/r29_27_tiles.py tile16 tile36` (rigidity, $e^{\min}=2$) and `uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 scripts/r29_27_tiles.py p44 p45` (log `attacks/round29-depth/logs/r29_27_tiles.log`): identities exact at every point, $K=17$, $|\Sigma|=9$, exponents $[0,0,0,0,2,2,2,2,4]$, $e^{\min}=4$.
- Layer 6: [[S0123]] (rigidity multiplicative) and the $e^{\min}$ formula of [[S0124]] for rigid spans with unique bases, applied twice.

## History

- 2026-10-10 created in round 29 by route 27.
- 2026-10-10 refereed Correct by round 29 route 33 (`attacks/round29-depth/33-referee-27.md`, S1140): $G_{16}$, $G_{36}$ rebuilt from the tile records of S0312 with own parser; identities exact; $\Sigma$ by the atom-flat enumerator `r29_02_rays` (not route 27's $5^M$ routine) and $e^{\min}$ by brute force over bases: $[0,0,2]$, $e^{\min}=2$ for both tiles, $K=17$, $|\Sigma|=9$, $[0^4,2^4,4]$, $e^{\min}=4$ for both products (`scripts/r29_33_tiles.py`); layer 6 by S0123/S0124 re-derived. `uses` + S0120 (rigid). Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
