---
id: S3902
aliases: [S3902]
kind: proposition
title: Rooted cross-shell forest shift has shallow remainders and vanishes on tree 3-cells
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2880, S3693, S3900, S3901]
assumes: []
concludes: []
related: [S3062, S3085, S3086]
proofs: [attacks/round35-repair/W2-G-note.md#sec-1]
referees: [attacks/round36-referee/referee-N24.md]
superseded_by:
tags: [2-adic, spanning-forest, cross-shell, slicing, successor]
lean:
statement_sha: d02bb5e7f24e8385
---

## Statement

In the setting of S2880, with $\varpi^3$-normalized pieces, let $\mathcal P$ be the set of components of the 2-cell graph $G_2$ of S2342(3) on $H_{\ge e_{\mathrm{sh}}+3}$, with roots $r_{\mathcal K}$. Let $p$ be a map from a subset of $\mathcal P$ to $\mathcal P$, without cycles, such that for each $\mathcal K$ in its domain $e_{p(\mathcal K)}-e_{\mathcal K}\in\{1,2\}$ and some $l_1\ne l_2\in p(\mathcal K)$, $l_3\in\mathcal K$ have $C_{\{l_1,l_2,l_3\}}^{\mathrm{deep}}\setminus U_{\le T_*}\ne\emptyset$. For $\mathcal K\in\mathcal P$ let $\mathcal K_*$ be the end of its $p$-chain, put $d_l:=\varpi^{e_{\mathcal K_*}-e_{\mathcal K}}c_{r_{\mathcal K_*}}$ for $l\in\mathcal K$ and $d_l:=0$ for $l\in H_{\mathrm{deep}}\setminus H_{\ge e_{\mathrm{sh}}+3}$. Then:

1. $c_l-d_l\in\varpi^{-e_{\mathrm{sh}}}R$ for all $l\in H_{\ge e_{\mathrm{sh}}+3}$.
2. If $\mathcal K,\mathcal K_3\in\mathcal P$ have the same chain end, $e_{\mathcal K}-e_{\mathcal K_3}=\delta\in\{1,2\}$, $l_1\ne l_2\in\mathcal K$, $l_3\in\mathcal K_3$ and $x\in C_{\{l_1,l_2,l_3\}}^{\mathrm{deep}}\setminus U_{\le T_*}$, then $\sum_{l\in T_{\mathrm{deep}}(x)}d_l\tau_l(x)=0$.

## Description

Successor of S3062, stating what route 39 Theorem 2.2(2) proves. By 1, $d$ is admissible in S3693, so $\binom nk\le|L|D_k(T_*)+h_{\Delta_d}(k)$ at $T_*=a_N-1+\lceil\frac k2(e_{\mathrm{sh}}+5)\rceil$, and by 2 the points of those 3-cells are outside $\Delta_d$.

What was wrong in the route. It takes an undirected spanning forest. Going up an edge divides by $\varpi^\delta$ and loses depth. In example E1 of the note, two chains from depth 6 meet at depth 3 and $\tilde c=\varpi^{-3}\notin\varpi^{-2}R$ at $e_{\mathrm{sh}}=0$, all edges of 2-cell type, so the route's bullet 1 is false. The route's last bullet, all gaps and all depths $e_3\ge e_{\mathrm{sh}}+1$, also fails: at $e_3\le e_{\mathrm{sh}}+2$ the third piece carries no shift while $\tau_{l_1}+\tau_{l_2}\ne0$. This agrees with gap (a) of `attacks/round35-repair/succ-05b-note.md`, section 5.

What changed. A parent map, as in the Description of S3693; components of the 2-cell graph, so that S3900 applies; third pieces in $H_{\ge e_{\mathrm{sh}}+3}$; gap in $\{1,2\}$. On a descent multiplication by $\varpi^\delta$ only helps, so 1 holds at $\varpi^{-e_{\mathrm{sh}}}R$ at any height, better than the route's $\varpi^{-(e_{\mathrm{sh}}+2)}R$.

Gap $\ge3$ on a linked pair needs no card: such cells are empty by S2682(2).

## Evidence

Note `attacks/round35-repair/W2-G-note.md`, section 1, including E1. No computation.

## History

- 2026-10-30 created in round 35 by agent W2-G. Successor of S3062, clause on the forest.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N24.md`): Correct. Descent telescopes by S3901 clause 2 and S2342(3); $\varpi^\delta$ only helps. Clause 2 is the closed formula for $d$ plus S3900. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
