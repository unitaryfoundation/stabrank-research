---
id: S3905
aliases: [S3905]
kind: lemma
title: Common isotropic subspace of a cluster and partition into constant relative phase subflats
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2860]
assumes: []
concludes: []
related: [S3064, S2524]
proofs: [attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md, attacks/round35-repair/W2-G-note.md#sec-3]
referees: [attacks/round36-referee/referee-N32.md]
superseded_by:
tags: [symplectic, isotropic, stabilizer-code, successor]
lean:
statement_sha: 682d54aac01c81a7
---

## Statement

Let $C=\{l_1,\dots,l_m\}$, $m\ge2$, be stabilizer pieces with $A_C=\bigcap_{l\in C}A_l=x_0+W_C\ne\emptyset$, and let $\mathcal T$ be a spanning tree on $C$. For each edge $(u,v)$ of $\mathcal T$ write $\overline{\tau_u}\tau_v=i^{\ell_{uv}}(-1)^{\beta_{uv}}$ on $A_C$ as in S2860. Let $W_C^0=\bigcap_{(u,v)}\ker(\ell_{uv}^{\mathrm{lin}}|_{W_C})$ and $2r_{uv}(A_C)=\mathrm{rank}(B_{\beta_{uv}}|_{W_C^0\times W_C^0})$. Then there is a subspace $U\le W_C^0$, totally isotropic for all $B_{\beta_{uv}}$, with $\mathrm{codim}_{W_C}U\le(m-1)+\sum_{(u,v)}r_{uv}(A_C)$, and $A_C$ is a disjoint union of at most $2^{\mathrm{codim}_{W_C}U+m-1}$ subflats on each of which $\overline{\tau_{l_1}}\tau_l$ is constant for every $l\in C$.

## Description

Successor of S3064, stating route 39 Theorem 4.1(2). Proof: take isotropic subspaces edge by edge; a form of rank $2r$ on $X$ has an isotropic subspace of codimension $r$, and restriction does not raise rank. On a coset of $U$ each $\ell_{uv}$ is constant and each $\beta_{uv}$ affine. Cut by those $m-1$ affine forms; ratios to $\tau_{l_1}$ are products along tree paths.

What was wrong with S3064: see S3904. Route Theorem 4.1(3) gets no successor: it restates S2881-S2883 on $A_C$ and has no user. Route 32 cites S3064(1)-(2) only, and those are S3904 and this card.

## Evidence

Route 39 Theorem 4.1(2); note `attacks/round35-repair/W2-G-note.md`, section 3. No computation.

## History

- 2026-10-30 created in round 35 by agent W2-G. Successor of S3064, clause on isotropic subspaces.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N32.md`): Correct. Edge-by-edge isotropic reduction, coset count and tree-path product all check against S2860 and route 39 Theorem 4.1(2). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
