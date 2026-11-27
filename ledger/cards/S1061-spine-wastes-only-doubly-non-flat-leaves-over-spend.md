---
id: S1061
aliases: [S1061]
kind: lemma
title: refined edge count - every spine block of a same-mode chain wastes a dimension for a 0/1 vector; only doubly non-flat leaves can over-spend, by one each
status: refereed
priority: archived
date: 2026-10-10
round: attacks/round29-depth
uses: [S0001, S0100, S0920, S0921, S0923, S1060]
related: [S0922, S0925, S1062, S1063]
proofs: [attacks/round29-depth/23-zero-one-shallow.md]
referees: [attacks/round29-depth/30-referee-23.md]
superseded_by:
tags: [chain, 0/1-target, rank-attaining, round29]
lean:
statement_sha: 19a768a7bac4a0ff
---

## Statement

In the setting of [[S1060]], let $t\in V\cap\{0,1\}^{2^n}$; for a block $b$ let $n_b$ be the value of $t$ on $N_b$, for a block $b$ at a level $\ge1$ let $g_b$ be the value of $t$ on its parent cell, and at level $L$ let $z_b$ be the value on $Z_L\cap T_b$ and $D_b=1$ if neither level set of $u'_b$ on $T_b$ is a flat, $D_b=0$ otherwise (if $N_b=\emptyset$ put $n_b=\beta_b$ at levels $<L$ and $n_b=z_b$ at level $L$; if $Z_L\cap T_b=\emptyset$ put $z_b=n_b$). Then for every choice of $\beta_p\in\{0,1\}$ for the blocks $p$ at levels $<L$,
$$M-\chi(t)\ \ge\ \sum_{p\text{ at levels}<L}\Big(1-[\beta_p\ne n_p]\,\chi(\mathbf 1_{N_p})\Big)\;+\;\#\{b\text{ at level }L:\ z_b=n_b\}\;-\sum_{b\text{ at level }L,\ z_b\ne n_b}D_b\,[g_b\ne\beta_{p(b)}].$$

## Description

The budget of [[S1060]] made exact: each block at a level $\ge1$ owns two dimensions (its incoming protrusion and its $u'$), each root two; with block constants $\beta$ every block of the spine (levels $<L$) costs at most one state plus a correction on $N_p$, a leaf with $z_b=n_b$ at most one, a leaf with the half-block pattern at most two, and three only if both its level sets are non-flat and its parent-cell value differs from the parent constant. Combined with sibling congruence ([[S0923]]: for every $0/1$ vector all leaves of one parent have the same type; a full-depth vector has a half-block leaf, so all leaves of at least one parent have the half-block pattern, with parent-cell values fixed by the leaf signs, $g_j-g_1=\epsilon_p(\epsilon_j-\epsilon_1)/2$) it says exactly where a $0/1$ rank-attaining chain span would have to pay for its spine: in fans of doubly non-flat leaves with mixed signs, at least as many over-spending leaves as spine blocks ([[S1063]]).

## Evidence

- Proof: `attacks/round29-depth/23-zero-one-shallow.md` Lemma 2.1 (Section 2).
- The optimal choice of $\beta$ is computed by a tree DP in `scripts/r29_23_dp.py` ([[S1062]]).

## History

- 2026-10-10 created in round 29 by route 23.
- 2026-10-10 refereed Correct after fixes by round 29 route 30 (`attacks/round29-depth/30-referee-23.md` Section 2): budget, spine and leaf costs re-derived; the scheme was built for every $0/1$ vector and every choice of spine constants on the chains of S1060's check and verified exactly ($\le M-\mathrm{RHS}$ terms). Fixes before first build: Statement conventions for empty cells (old: "... $D_b=0$ otherwise. Then for every choice"; new: "... $D_b=0$ otherwise (if $N_b=\emptyset$ put $n_b=\beta_b$ at levels $<L$ and $n_b=z_b$ at level $L$; if $Z_L\cap T_b=\emptyset$ put $z_b=n_b$). Then for every choice"); sibling-congruence wording in the Description; `uses` + S0921. Status set to refereed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
