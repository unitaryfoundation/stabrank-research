---
id: S3983
aliases: [S3983]
kind: lemma
title: Residual phantom deletion in the pair-collapsed deep web and discrepancy drop-out
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2880]
assumes: []
concludes: []
related: [S3166, S3984, S3985]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md#thm-61]
referees: [attacks/round36-referee/referee-N95.md]
superseded_by:
tags: [round35, Dicke, pair-exchange, residual-phantom-cluster]
lean:
statement_sha: 34ab53d7bd009e1d
---

## Statement

In the setting of [[S2880]], let $r_{\mathrm{deep}}(x):=\mathbf 1_{\Lambda_k}(x)-\widetilde G_H(x)$ on $\mathbb F_2^n\setminus U_{\le T_*}$. For $T\subseteq H_{\mathrm{deep}}$ with $A_T\ne\emptyset$ and $P\subseteq T\cap H_{\ge e_{\mathrm{sh}}+3}$ put
$$r_P^{\mathrm{deep}}(x):=\sum_{\mathcal K\in\mathrm{Comp}(\widehat\Gamma_2^{\mathrm{deep}})}c_{r_{\mathcal K}}\sum_{l\in P\cap\mathcal K}\tau_l(x)\qquad(x\in A_T).$$
A residual phantom subcluster on $A_T$ is a non-empty $P$ with $r_P^{\mathrm{deep}}\equiv0$ on $A_T$; every pair $\{u,v\}\subseteq T\cap\mathcal K$ with $\tau_u+\tau_v\equiv0$ on $A_T$ is one. For a maximal family of pairwise disjoint residual phantom subclusters $P_1,\dots,P_r$ on $A_T$ put $T_{\mathrm{deep}}^{\mathrm{red}}:=(T\cap H_{\ge e_{\mathrm{sh}}+3})\setminus\bigsqcup_jP_j$. Then $r_{T\cap H_{\ge e_{\mathrm{sh}}+3}}^{\mathrm{deep}}=r_{T_{\mathrm{deep}}^{\mathrm{red}}}^{\mathrm{deep}}$ on $A_T$; $r_{\mathrm{deep}}=r_{T_{\mathrm{deep}}^{\mathrm{red}}}^{\mathrm{deep}}$ on $C_T^{\mathrm{deep}}\setminus U_{\le T_*}$; and if $T_{\mathrm{deep}}^{\mathrm{red}}=\emptyset$, then $(C_T^{\mathrm{deep}}\setminus U_{\le T_*})\cap\Delta_3(H_{\mathrm{deep}})=\emptyset$.

## Description

Clauses (1) and (2a) of [[S3166]], true. The two identities are the formula of [[S2880]](2) with the vanishing sums removed: pieces of $H_{\le e_{\mathrm{sh}}+2}$ carry no term, and on the punctured cell $T_{\mathrm{deep}}(x)=T$. The drop-out is the definition of $\Delta_3$.

Residual clusters are phantom for the root coefficients $c_{r_{\mathcal K}}$, not for the $c_l$. This is why the argument does not go through for the clusters of [[S3970]].

The sealed card also lists the case $\rho_{\mathrm{eff}}(r_T^{\mathrm{deep}},A_T)=0$. That is $r_T^{\mathrm{deep}}\equiv0$, and the same conclusion holds.

## Evidence

Route 44 Theorem 6.1(1), (2) first bullet, and proof. Checked by referee R18.

## History

- 2026-10-30 created in round 35 by agent W2-J as successor of S3166(1), (2a).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N95.md`): Correct. Additivity of $r_P^{\mathrm{deep}}$ over disjoint $P$, the S2880(2) identity with $T_{\mathrm{deep}}(x)=T$ on the cell, and the definition of $\Delta_3$. S3160 is not needed. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
