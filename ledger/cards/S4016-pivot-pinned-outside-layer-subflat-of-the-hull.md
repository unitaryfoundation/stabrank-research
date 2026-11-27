---
id: S4016
aliases: [S4016]
kind: theorem
title: Pivot-pinned outside-layer subflat of the hull carrying the full cell support
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2781, S2820, S2824, S3760, S4010, S4011]
assumes: []
concludes: []
related: [S3201, S2825]
proofs: [attacks/round35-repair/W2-L-note.md#s4016, attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md#thm-21]
referees: [attacks/round37-referee/referee-R13.md]
superseded_by:
tags: [round35, layer-cell-hull, pivot-pinning, outside-layer]
lean:
statement_sha: 474741a76d1c8cbe
---

## Statement

In the setting of [[S4010]], let $T\subseteq H$ with $\Omega_T^\circ\ne\emptyset$, $d_*=d_*(T)$, $r_1=r_1(T)$, and $D_T^*=\deg_{\mathbb F_2}\big(P_T^{\ne0}|_{F_*(T)}\big)$ as in [[S3760]]. If $d_*\ge k-r_1+1+D_T^*$ (in particular if $d_*\ge k-r_1+1+3(|T|-1)$), there is an affine flat $F_+\subseteq F_*(T)$ of dimension $d_*-(k-r_1+1)$ with $F_+\subseteq\Lambda_{k+2}\cup\Lambda_{k+4}\cup\cdots$ and $g_T^H|_{F_+}\not\equiv0$. Consequently
$$|F_+\cap\mathcal P_T|\ge2^{\dim F_+-b^*(T,F_+)},\qquad\sum_{\substack{l\in H\setminus T\\A_l\cap F_+\ne\emptyset}}2^{-\mathrm{codim}_{F_+}(A_l\cap F_+)}\ge2^{-b^*(T,F_+)}-|L|\,2^{T_*-\dim F_+}.$$

## Description

Route 46 Theorem 2.1(3). No $D_k$ term appears because $F_+$ avoids $\Lambda_k$ altogether; the price is $k-r_1+1$ pinned coordinates. The hypothesis is on the true degree of $P_T^{\ne0}$, which exceeds $b^*$ at $|T|=2$.

Successor of S3201 clause 4, which took a translate of $E_*^{(0)}(x_0)$ of the wrong codimension and used $b^*$ in place of the degree.

## Evidence

`attacks/round35-repair/W2-L-note.md`, section S4016.

## History

- 2026-10-30 created in round 35 by agent W2-L, successor of S3201 clause 4.
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R13.md`): Correct. S2824(2) applies at layer $k-r_1$ to the projected hull; $k-r_1\ge1$ follows from $d_*\ge1$; weights lift by $r_1$; S4011 and the union bound give both displays. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
