---
id: S3970
aliases: [S3970]
kind: definition
title: phantom clusters, phantom-reduced sets, effective local phase rank and unit indicators
status: stated
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S0041, S2620, S2621]
assumes: []
concludes: []
related: [S3160, S3164]
proofs: []
referees: []
superseded_by:
tags: [round35, dicke, phantom-cluster, effective-rank, definition]
lean:
statement_sha: 2a1757ed4d85272e
---

## Statement

In the setting of [[S2621]], with every $\tau_l$ a Clifford phase as in [[S2620]], write $A_S:=\bigcap_{l\in S}A_l$ and $g_S^H:=\sum_{l\in S}c_l\tau_l$ on $A_S$ for $S\subseteq H$, with $g_\emptyset^H:=0$. Let $T\subseteq H$ be non-empty with $A_T\ne\emptyset$, and let $F\subseteq A_T$ be a non-empty affine flat.

- A global phantom cluster is a non-empty $P\subseteq H$ with $A_P\ne\emptyset$ and $g_P^H\equiv0$ on $A_P$.
- A local phantom subcluster on $F$ is a non-empty $P\subseteq T$ with $g_P^H|_F\equiv0$.
- For pairwise disjoint local phantom subclusters $P_1,\dots,P_r$ on $F$ ($r\ge0$), the phantom-reduced set is $T_{\mathrm{red}}:=T\setminus\bigsqcup_{j=1}^rP_j$. It depends on the family; a statement about $T_{\mathrm{red}}$ means every such family.
- For $S\subseteq T$, $\rho_S(F):=\dim_{\mathbb C}\mathrm{span}\{\tau_l|_F:l\in S\}$, so $\rho_\emptyset(F)=0$.
- $\mathrm{Rel}(T,F):=\{\alpha\in\mathbb C^T:\sum_{l\in T}\alpha_l\tau_l|_F\equiv0\}$, $c_T:=(c_l)_{l\in T}$, and $\mathcal W_{\mathrm{phan}}(T,F):=\mathrm{span}_{\mathbb C}\{\sum_{l\in P}c_l\delta_l:P\subseteq T,\ g_P^H|_F\equiv0\}$, where $\delta_l$ is the standard basis vector of $\mathbb C^T$.
- The effective local phase rank is $\rho_{\mathrm{eff}}(T,F):=\min\{\rho_S(F):S\subseteq T,\ g_T^H|_F\in\mathrm{span}_{\mathbb C}\{\tau_l|_F:l\in S\}\}$, and $\rho_{\mathrm{eff}}(T):=\rho_{\mathrm{eff}}(T,A_T)$.
- The unit-modulus indicator is $P_T^{\in\mu_4}:A_T\to\mathbb F_2$, $P_T^{\in\mu_4}(x):=\mathbf 1_{g_T^H(x)\in\mu_4}$. When all $c_l\in\mathbb Q(i)^\times$, with $\varpi=1+i$ and $R=\mathbb Z_{(2)}[i]$, the unit-valuation indicator is $P_T^{\in R^\times}(x):=\mathbf 1_{v_\varpi(g_T^H(x))=0}$.
- When all $c_l\in\mathbb Q(i)^\times$: $e_l:=-v_\varpi(c_l)$, and for non-empty $S\subseteq H$, $e_{\max}(S):=\max_{l\in S}e_l$ and $S_{\max}:=\{l\in S:e_l=e_{\max}(S)\}$.

## Description

The vocabulary of route 44, in one place. [[S3160]] carried these definitions inside a sealed theorem with a false clause, and many cards cite it only for them: S3163, S3165, S3380-S3389, and the round-35 cards S3700-S3702, S3707. They can cite this card instead.

One change from S3160: "non-empty" is in the definition of a local phantom subcluster, as in route 44 Definition 1.1(2). Without it the claim $|P_j|\ge2$ fails for $P_j=\emptyset$ (referee R17). The indicators come from [[S3164]].

$\rho_{\mathrm{eff}}$ makes sense for any coefficient vector in place of $c_T$. The minimiser $S$ lies in $T$, not in $T_{\mathrm{red}}$; see [[S3972]].

## Evidence

Route 44: `attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md`, Section 1 and Definition 1.1, Theorem 1.2(2), Section 5.

## History

- 2026-10-30 created in round 35 by agent W2-J from route 44, to hold the definitions of S3160 and S3164.
