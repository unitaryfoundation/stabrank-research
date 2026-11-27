---
id: S3864
aliases: [S3864]
kind: theorem
title: fixed-k escape thresholds on parity sub-hulls for k = 3, 5, 7
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2620, S2621, S3760, S3764, S3765, S3767, S3768, S3770, S3772, S3860, S3863]
related: [S2985, S3773, S3775]
proofs: [attacks/round35-repair/W2-E-note.md]
referees: [attacks/round36-referee/referee-N82.md]
superseded_by:
tags: [project-b, fixed-k, escape, parity-sub-hull]
statement_sha: 3830f6f6ee312569
---

## Statement

In the setting of [[S3760]], let $k\in\{3,5,7\}$, $c_l\in\mathbb Q(i)$, let $T$ be active, $m=|T|$, $\Omega_{T,a}^\circ\ne\emptyset$, $F:=F_*(T,a)$, $d:=\dim F$, $B:=F\cap(U_{\le T_*}\cup U_T^H)$.

1. If $m=1$, or $e_j\le1$ for all $j\ge2$, or $m=2$ with $e_1\ge3$, or $m=3$ with $e_1=e_2>e_3\ge1$ and $e_1,e_3\ne2$, then $B\ne\emptyset$ as soon as $d\ge4,6,8$ for $k=3,5,7$.
2. If $m=2$ with $e_1\ge1$, or $m=3$ with $e_1=e_2>e_3\ge1$, then $B\ne\emptyset$ as soon as $d\ge10,14,18$ for $k=3,5,7$.
3. For every $m$, $B\ne\emptyset$ as soon as $d\ge d_0^*(2(m-1),k)$.

## Description

Successor of S2985(1). The escape set includes $U_{\le T_*}$, as the sealed clause 1 does. In each case there is an exponent $D$ with $|\mathrm{supp}(P_T^{\ne0}|_F)|\ge2^{d-D}$: $D=0$ in part 1 ([[S2621]](3) at $m=1$, [[S3765]], [[S3768]], [[S3770]]), $D=2$ in part 2 ([[S3767]] with [[S2620]](3), [[S3772]]), $D=2(m-1)$ in part 3 ([[S3764]] with [[S2620]](3)). Then [[S3863]] with [[S3860]] applies. Numbers: $d_0^*(0,k)$ and $d_0^*(2,k)$.

What changed. The case "$e_1>e_2\ge e_3$" of S2985(1) is dropped: an active cell with $e_1\ge1$ has a top tie, so it is vacuous (R11, recard-35). The hull bound $D_T^*\le3m-4$ of S2985(1) is [[S3775]], which needs its own referee; the route proves $3(m-1)$, [[S3861]]. The sealed codimension clause is [[S2842]](2). For every 3-cell, not only deep ones, [[S3773]] gives $D=2$.

## Evidence

W2-E-note section 2. Route 35 Theorem 2.1 for the regimes, via the recard-35 cards. R11 note on S2985, first two bullets.

## History

- 2026-10-30 created in round 35 wave 2 by agent W2-E, successor of S2985(1).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N82.md`): Correct. Each regime gives $D=0$, $2$ or $2(m-1)$ from the cited cards; $B=\emptyset$ feeds S3863; $d_0^*(0,k)=4,6,8$ and $d_0^*(2,k)=10,14,18$ recomputed by hand. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
