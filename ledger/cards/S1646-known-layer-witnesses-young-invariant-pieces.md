---
id: S1646
aliases: [S1646]
kind: computation
title: every piece of every known layer witness for n <= 10 is phase-invariant under a Young group with a block of size >= d-1; layer-carrying pieces have sigma >= d-1
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round30-structure
uses: [S0041, S0726, S0765, S1640]
related: [S1641, S1644, S1645, S1647, S0371, S0760]
proofs: [attacks/round30-structure/02-flat-layer-stability.md, scripts/r30_02_wit.py]
referees: [attacks/round30-structure/09-referee-02.md]
superseded_by:
tags: [Dicke, computation, ground-truth, symmetry, geometry]
statement_sha: c4009fb88b598b58
---

## Statement

For every piece $s=\tau\mathbf 1_A$ ($d=\dim A$) of each of the 18 witness decompositions listed in [[S0726]] (Dicke cells with $n\le10$ and $W_n$, $4\le n\le8$): (1) $|A\cap\Lambda_k|$ satisfies the bound of [[S1640]](b); (2) if $|A\cap\Lambda_k|\ge\binom dk$ then $\sigma(A)\ge d-1$, and $\sigma(A)\in\{d,d+1\}$ except at three pieces (one at $(9,2)$ with $d=2$, two at $(10,2)$ with $d=6$ and swap classes of sizes $5,3$); (3) if $d\ge3$, the transpositions fixing $s$ (support and phase) generate a Young group with a block of size $\ge d-1$, and with the full largest swap class of $A$ at every cell with $n\le8$; (4) at $(10,2)$ the six pieces of the web $J_2$ of [[S0765]] are all fixed by $S_{B'}$ for one $5$-set $B'$, the two pieces of the sieve pair $J_1$ by $S_R$ for the complementary $5$-set $R$, and two pieces of $J_2$ ($d=5$) meet $\Lambda_2$ in one point each.

## Description

Ground truth for route 02's stability theory: the pieces of optimal and near-optimal layer decompositions are of the extremal type of [[S1641]] (parity subcubes or coordinate subcubes, up to one coordinate), and their phases are Young-symmetric too, which is the hypothesis of [[S1645]]. Item (4) confirms the $5+5$ coordinate split of [[S0765]] that its referee had not re-checked, and shows that a deep exact 2-cover web can contain sparse pieces (relative density $0.1$). This structure is far stronger than any cover can force ([[S1644]]), so it is a property of rank attainment or of the search that found the witnesses. Phase invariance is tested exactly: $s(\tau x)=s(x)$ on the support for each transposition $\tau$ inside a swap class. Transpositions outside swap classes can also fix $s$ (pointwise, when $x_a=x_b$ on $A$), but only between coordinates whose swap classes are singletons, so the reported blocks of size $\ge2$ are exactly the blocks inside swap classes, which is the form of [[S1647]].

## Evidence

`uv run --with numpy python scripts/r30_02_wit.py all` and `uv run --with numpy python scripts/r30_02_wit.py --blocks D92 D102` (laptop only: reads the private witness files through `scripts/r29_06_layer.py`, prints only numbers). Route file Computed 5.1.

## History

- 2026-10-10 created in round 30 by route 02.
- 2026-10-10 refereed Correct by round 30 route 09 (`attacks/round30-structure/09-referee-02.md`): both commands re-run on the laptop; every number in (1) to (4) matches the printed table (18 cells = 16 Lean witnesses including both $W_5$ ones, plus $(9,2)$, $(10,2)$; $J_1$, $J_2$ as in [[S0765]]'s referee). Description sentence added on transpositions outside swap classes. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
