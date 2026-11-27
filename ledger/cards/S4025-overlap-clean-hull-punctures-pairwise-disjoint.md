---
id: S4025
aliases: [S4025]
kind: theorem
title: Punctures of an overlap-clean hull are pairwise disjoint with Kraft sum below 1
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S4010, S4014]
assumes: []
concludes: []
related: [S3205, S2801, S3804]
proofs: [attacks/round35-repair/W2-L-note.md#s4025, attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md#thm-61]
referees: [attacks/round37-referee/referee-R13.md]
superseded_by:
tags: [round35, layer-cell-hull, kraft, overlap-clean]
lean:
statement_sha: 915afa9c8fbc969b
---

## Statement

In the setting of [[S4010]], let $T\subseteq H'\subseteq H$ with $\Omega_T^\circ\ne\emptyset$, and suppose every point of $F_*(T)$ lies in at most $|T|+1$ of the flats $A_l$, $l\in H'$. Put $B^*_l:=F_*(T)\cap A_l$ and $c^*_l:=\mathrm{codim}_{F_*(T)}(B^*_l)$ for $l\in H'\setminus T$ with $B^*_l\ne\emptyset$. Then the $B^*_l$ are pairwise disjoint,
$$\sum_l2^{-c^*_l}=\frac{\big|\bigcup_lB^*_l\big|}{|F_*(T)|}<1,$$
and at most three of them have $c^*_l=2$.

## Description

Route 46 Theorem 6.1(2)(b) for all cell sizes; there $|T|=4$ and $H'=H_{\mathrm{deep}}$. It is the analogue of S2801(3), which treats 3-cells.

## Evidence

`attacks/round35-repair/W2-L-note.md`, section S4025.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3205.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R13.md`): Correct. Each point of $F_*(T)$ uses all of $T$, so meets at most one further flat; the union misses $\Omega_T^\circ$; sum $<1$ excludes four terms of size $\frac14$. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
