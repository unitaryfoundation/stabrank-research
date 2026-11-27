---
id: S1220
aliases: [S1220]
kind: theorem
title: paired edge count - parallel leaves fuse, so only unpairable over-spending leaves can pay back the spine
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0920, S0921, S0923, S1060, S1061]
related: [S0922, S0925, S1062, S1063, S1221, S1222]
proofs: [attacks/round29-depth/31-fan-rank.md]
referees: [attacks/round29-depth/34-referee-31.md]
superseded_by:
tags: [chain, 0/1-target, rank-count, rank-attaining, round29]
lean:
statement_sha: 9828b83f3ad9ff3c
---

## Statement

Let $V$ be the span of a same-mode sign chain satisfying (i) and (iii) of [[S0920]], with arbitrary level quadratics, linearly independent pieces and $M=\dim V=2\beta_0+2E$ ([[S1060]]); call the root and the non-leaf blocks the spine. For a leaf $j$ with parent $p(j)$ let $F_j$ be its parent cell, $T_j=F_j+c_j$ the leaf flat and $g_j$ the value of $t$ on $F_j$. A parallel pairing is a set of disjoint pairs of leaves $\{j,j'\}$ with $F_j$ and $F_{j'}$ parallel. Then for every $t\in V\cap\{0,1\}^{2^n}$ and every parallel pairing,
$$\chi(t)\le M-\#\mathrm{spine}+u,$$
where $u$ is the number of unpaired leaves $j$ on which $t\mathbf 1_{T_j}$ is the indicator of a level set $Y_j$ of $u'_j$ with $Y_j$ and $T_j\setminus Y_j$ both non-flat, and $g_j\ne n_{p(j)}$ (the value of $t$ on the cell $N_{p(j)}$ of the parent; if $N_p=\emptyset$, $n_p\in\{0,1\}$ may be fixed arbitrarily and the bound holds for each choice).

## Description

This refines Lemma 2.1 of route 23 ([[S1061]]) by a global, cross-leaf merge. Take the block constants $\beta=n$ on the spine and $0$ on half-block leaves. The edge groups $\pm\mathbf 1_{F_j}$ of two parallel parent cells then fuse into one stabilizer state, because $F_j\sqcup F_{j'}$ is a flat and the vector is $\pm1$ (or $0$) on its two hyperplane cosets ([[S0921]] Lemma 2.1). Parallelism is the exact condition: two disjoint flats of equal dimension have a flat union iff they are parallel. The halves $\frac12\mathbf 1_{T_j}$ of the residuals $\mathbf 1_{Y_j}=\frac12\mathbf 1_{T_j}+\frac12(2\mathbf 1_{Y_j}-\mathbf 1_{T_j})$ of two parallel leaves fuse in the same way. So a pair of leaves costs at most $4$, which is its budget, and an unpaired leaf over-spends by at most one. The spine wastes one dimension per block. The minimum of $u$ over parallel pairings is the number of parallel classes of leaves (equal direction spaces of the parent cells) that consist of an odd number of over-spending leaves and no other leaf. So a rank-attaining $0/1$ vector in a chain, of any depth, needs at least $\#\mathrm{spine}$ such classes ([[S1222]]). The proof is a short count; see the route file, Section 2.

## Evidence

- `attacks/round29-depth/31-fan-rank.md` Theorem 2.1.
- Explicit decompositions verified exactly: `scripts/r29_31_pair.py`, `scripts/r29_31_ub_main.py` (see [[S1221]]).
- Referee re-implementation of the bare scheme (no merging), exact: `uv run --with numpy python scripts/r29_34_gen.py attacks/round29-depth/data/r29_31_M10.json all` (every $0/1$ vector $\le9=M-\#\mathrm{spine}$); watchdog run on `r29_31_M22.json all` (log `attacks/round29-depth/logs/r29_34_gen_M22_all.log`: all $32193$ dumped $0/1$ vectors of $15$ spans $\le19=M-\#\mathrm{spine}$, $0$ failures; the dump is route 16's enumeration, completeness not certified).

## History

- 2026-10-10 created in round 29 by route 31.
- 2026-10-10 refereed Correct after fixes by round 29 route 34 (`attacks/round29-depth/34-referee-31.md` Sections 2, 4): both fusions and the spine count re-derived, and parallelism shown to be the exact condition; the scheme rebuilt from scratch and verified exactly at $M=6,10,22$. Fixes before first build: Statement convention for $N_p=\emptyset$ (old: "(the value of $t$ on the non-child cell of the parent)."; new: "(the value of $t$ on the cell $N_{p(j)}$ of the parent; if $N_p=\emptyset$, $n_p\in\{0,1\}$ may be fixed arbitrarily and the bound holds for each choice)."). Description: the exact minimum of $u$ over pairings. `uses` gained S0921, S0923. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
