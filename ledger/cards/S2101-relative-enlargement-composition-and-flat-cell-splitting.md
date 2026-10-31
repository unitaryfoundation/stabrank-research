---
id: S2101
aliases: [S2101]
kind: theorem
title: flat vs non-flat cell splitting - r(V, V^cell) is at most the maximum of epsilon_T on non-flat cells and a_max(V_T) on flat cells
status: refereed
priority: high
date: 2026-10-14
round: attacks/round30-structure
uses: [S0100, S0420, S0425, S0710, S2100]
related: [S1908, S0131, S0544, S1100, S2107, S2108, S2109, S2161, S2162, S2163, S2221, S2260, S2261]
proofs: [attacks/round30-structure/22-cell-closure.md]
referees: [attacks/round30-structure/30-referee22-acell-pipeline.md, attacks/round36-referee/referee-N38.md]
superseded_by:
tags: [lattice, cells, multiplicity, enlargement, single-flat, round30]
statement_sha: 395fbaa19bdec7b9
---

## Statement

With the notation of [[S2100]], call a realised $T$ a *flat cell* if $\Omega_T=A_T$, and a *non-flat cell* if $\Omega_T\subsetneq A_T$ (which forces $|T|\le\mu-1$). For each flat cell $T$ let $V_T=\mathrm{span}\{\tau_l\mathbf 1_{A_T}:l\in T\}\subseteq V^{\rm cell}$ (a single-flat span of dimension $\rho_T\le|T|\le\mu$). Then:
(i) For any stabilizer-spanned $V\subseteq W\subseteq U$, $r(V,U)\le r(V,W)+r(W,U)$; and if every $t\in L_V$ decomposes as $t=t_0+\sum_{\alpha}t_\alpha$ with $t_\alpha\in L_{W_\alpha}$ ($W_\alpha\subseteq W$) and $\varpi^{e_0}t_0\in L_S(W)$, then $r(V,W)\le\max(e_0,\max_\alpha a_{\max}(W_\alpha))$.
(ii) $r(V,V^{\rm cell})\le\max\big(\max_{T\ \text{non-flat}}\epsilon_T(V),\ \max_{T\ \text{flat}}a_{\max}(V_T)\big)\le\max\big(\max_{T\ \text{non-flat}}\epsilon_T,\ \max_{T\ \text{flat}}a_{\max}(V_T)\big)$.
(iii) Consequently $\varpi^{2\lceil\log_2\mu\rceil}L_V\subseteq L_S(V^{\rm cell})$ holds unconditionally for all $\mu\le4$ with arbitrary $\mu_4$ phases and for all $\mu\le6$ with real phase ratios; at $\mu=5$ (general $\mu_4$) and $\mu=7$ (real) non-flat cells satisfy $\epsilon_T\le5\le6$ and $\epsilon_T\le6$ respectively, so [[S1908]] at $\mu=5$ (general) and $\mu=7$ (real) reduces purely to single-flat spans of dimension $5$ (general) and $7$ (real) having $a_{\max}\le6$.

## Description

For a flat cell $T$, $t\mathbf 1_{A_T}=t\mathbf 1_{\Omega_T}\in L_{V_T}$, so $\varpi^{a_{\max}(V_T)}t\mathbf 1_{A_T}\in L_S(V_T)\subseteq L_S(V^{\rm cell})$. Subtracting $\sum_{T\ \rm flat}t\mathbf 1_{A_T}$ leaves an integral vector $t_0$ that vanishes on all flat cells and equals $t$ on all non-flat exact regions $\Omega_U$, to which [[S2100]] applies with exponent $\max_{U\ \text{non-flat}}\epsilon_U(V)$. Since any $T$ of size $\mu$ is maximal in $\mathcal I(B)$, it is automatically a flat cell, so non-flat cells have $|T|\le\mu-1$. At $\mu=4$, non-flat cells have $|T|\le3$ so $\epsilon_T\le s(3)\le3\le4$ ([[S2100]]), while flat cells have dimension $\le4$ so $a_{\max}(V_T)\le4$ ([[S0425]]). This resolves the $\mu=4$ obstruction where $e(B^{\rm cell})=5>4$.

## Evidence

`attacks/round30-structure/22-cell-closure.md` Section 1.3 (Proposition 1.3) and Section 1.4 (Theorem 1.6, Corollary 1.7).

## History

- 2026-10-14 created in round 30 by route 22.
- 2026-10-14 refereed Correct by round 30 route 30 (attacks/round30-structure/30-referee22-acell-pipeline.md Section 1.2): monotonicity/subadditivity of r(V,W), flat-cell splitting, and unconditional S1908 for mu <= 4 general and mu <= 6 real verified; extended to mu=5 general in S2161 and mu <= 8 real in S2162, S2221. Status set to refereed.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N38.md`): Correct. Subadditivity, flat/non-flat splitting and (iii) check; $\mu=4$ needs S0425 on flat cells and $s(3)\le3$ on non-flat cells, and both hold. |
