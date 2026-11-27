---
id: S3984
aliases: [S3984]
kind: theorem
title: A residual phantom-reduced core of size one empties the punctured deep cell
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2880, S3983]
assumes: []
concludes: []
related: [S3166, S3985]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md#thm-61]
referees: [attacks/round36-referee/referee-N95.md]
superseded_by:
tags: [round35, Dicke, pair-exchange, residual-phantom-cluster, cell-extinction]
lean:
statement_sha: 09bb6a07883251ff
---

## Statement

In the setting of [[S3983]], if $T_{\mathrm{deep}}^{\mathrm{red}}=\{l_*\}$, then $C_T^{\mathrm{deep}}\setminus U_{\le T_*}=\emptyset$, that is, $A_T\setminus U_{\le T_*}\subseteq\bigcup_{l'\in H_{\mathrm{deep}}\setminus T}(A_T\cap A_{l'})$. In particular this holds for every $T\subseteq H_{\ge e_{\mathrm{sh}}+3}$ of size $2r+1$, $r\ge1$, containing $r$ pairwise disjoint pairs, each lying in one component of $\widehat\Gamma_2^{\mathrm{deep}}$ and anti-aligned on $A_T$.

## Description

Clause (2b) of [[S3166]], true. On the punctured cell $r_{\mathrm{deep}}=c_{r_{\mathcal K}}\tau_{l_*}$ has valuation $-e_{\mathcal K}\le-(e_{\mathrm{sh}}+3)$, while [[S2880]](1) puts $\mathbf 1_{\Lambda_k}-\widetilde G_H$ in $\varpi^{-(e_{\mathrm{sh}}+2)}R$. The "in particular": the $r$ pairs leave a singleton, and a singleton is not phantom, so the family is maximal.

The cell is empty both inside and outside $\Lambda_k$.

## Evidence

Route 44 Theorem 6.1(2) second bullet and proof. Checked by referee R18.

## History

- 2026-10-30 created in round 35 by agent W2-J as successor of S3166(2b).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N95.md`): Correct. $c_{r_{\mathcal K}}\tau_{l_*}$ has valuation at most $-(e_{\mathrm{sh}}+3)$; $\mathbf 1_{\Lambda_k}-\widetilde G_H$ lies in $\varpi^{-(e_{\mathrm{sh}}+2)}R$ by S2880(1) and the definition of $H_{\mathrm{sh}}$. The "in pa
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
