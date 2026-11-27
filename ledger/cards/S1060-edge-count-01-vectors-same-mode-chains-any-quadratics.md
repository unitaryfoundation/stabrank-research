---
id: S1060
aliases: [S1060]
kind: theorem
title: edge count - 0/1 vectors of same-mode chains with any level quadratics have chi(t) <= beta0 + E + sum of leaf costs; no rank attainment when leaves have a flat level set
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0562, S0920, S0921, S0923]
related: [S0922, S0925, S0670, S0380, S0381, S1061, S1062, S1063]
proofs: [attacks/round29-depth/23-zero-one-shallow.md]
referees: [attacks/round29-depth/30-referee-23.md]
superseded_by:
tags: [chain, 0/1-target, rank-attaining, exchange, round29]
lean:
statement_sha: 7536c7ed6b077013
---

## Statement

Let $V$ be the span of a same-mode sign chain ([[S0920]]: conditions (i) and (iii), level quadratics arbitrary) with levels $0,\dots,L$, $L\ge1$, pieces linearly independent, $M=\dim V$. Let $\beta_0$ be the number of level-$0$ blocks and $E$ the number of blocks at levels $\ge1$. Then $M=2\beta_0+2E$, and every $t\in V\cap\{0,1\}^{2^n}$ satisfies
$$\chi(t)\le\beta_0+E+\sum_{b\text{ at level }L}c_b(t),$$
where $c_b(t)=0$ if $t$ is constant on $T_b\times\{L\}$, $c_b(t)\le1$ if one of the two level sets of $u'_b$ on $T_b$ is a flat (or empty), and $c_b(t)\le2$ always. In particular, if at every level-$L$ block one level set of $u'_b$ is a flat, then $\chi(t)\le M-\beta_0-I$ with $I$ the number of blocks at levels $1,\dots,L-1$, so $V$ is not a rank-attaining span of any $0/1$ vector.

## Description

Generalises the $0/1$ parts of [[S0921]] and [[S0922]] to arbitrary quadratics at all levels (route 16 Question 4.2 for chains satisfying (iii)), including $L=1$. [[S0922]] is a corollary with a better constant ($I\ge\beta'_+$); for two-strand chains the bound is $2L+3$, one more than the $0/1$ count $2L+2$ of [[S0921]] (the level-$0$ saving is not used). A level set of a quadratic on a flat is a flat iff the quadratic is affine or a product of two affine forms plus a constant (affine halvings, codimension-$2$ flips, quarter steps). Proof: write $t$ on each block as a block constant $n_b\mathbf 1_{T_b}$ (the value on the non-child cell $N_b$) plus corrections $(h_{b,j}-n_b)\mathbf 1_{F'_j}$ on its child cells; pair each child correction with the child's block constant. The pair lives on $\mathrm{supp}\,B_{F'_j}$, a flat split by the level into two hyperplane cosets, with values in $\{0,\pm1\}$, so it is one stabilizer state (Lemma 2.1 of route 16, as in [[S0921]]). What remains is one state per root and a residual on each leaf. The chain spends two dimensions per protrusion ($B_F$ and the child's $u'$), a $0/1$ vector one; this is where depth (each protrusion halves, [[S0923]]) and rank part ways. The values of $t$ enter only through that gluing step, which needs differences of values in $\{0\}\cup u\mu_4$ for one unit $u$, so the proof covers $\{0,u\}$-valued vectors. For $\{0,\pm1\}$-valued and unit-supported vectors the argument fails ($1-(-1)=2$ and $1-i$ are not units), though the bound itself is not shown to fail (in two-strand chains [[S0921]] gives $2L+3$ for every unit-supported vector). For generic integral vectors the conclusion is false: they are rank-attaining in two-strand chain spans ([[S0380]], [[S0381]] with [[S0663]]). Quarter chains (codimension-$2$ child flats, non-flat complements) escape the blockwise count of [[S0921]] but not this one ([[S1062]]). Leaves on which neither level set is a flat can over-spend; see [[S1061]], [[S1063]].

## Evidence

- Proof: `attacks/round29-depth/23-zero-one-shallow.md` Lemma 1.1, Theorem 1.2.
- Exact check of the decomposition of the proof on every $0/1$ vector of quarter and two-strand chains ($M=6,10$): `uv run --with numpy python scripts/r29_23_edge.py quarter 5 1 2 3 1` (and `quarter 7 2 2 3 1`, `half 5 2 2 3 2`), $0$ failures, term counts $\le\beta_0+E+\Lambda$.

## History

- 2026-10-10 created in round 29 by route 23.
- 2026-10-10 refereed Correct after fixes by round 29 route 30 (`attacks/round29-depth/30-referee-23.md` Section 1): bijection child flats to blocks, cell constancy, Lemma 1.1, the leaf cases and the count re-derived; the decomposition was rebuilt by independent exact code (`scripts/r29_30_run.py`, `scripts/r29_30_adapt.py`) and checked on every $0/1$ vector of explicit and random fan, quarter and two-strand chains ($M=6,10$). Fixes to the Description only: the use of the $0/1$ values is in the gluing step alone, and the proof (not the bound) fails for $\{0,\pm1\}$-valued and unit-supported vectors; [[S0922]] is a corollary with a better constant; `uses` + S0923. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
