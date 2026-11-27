---
id: S3975
aliases: [S3975]
kind: proposition
title: Extinction of cells of effective phase rank 0 and 1
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2621, S3970, S3971, S3972, S3973]
assumes: []
concludes: []
related: [S3161, S3163]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md#thm-21]
referees: [attacks/round37-referee/referee-R30.md]
superseded_by:
tags: [round35, Dicke, phantom-cluster, effective-rank, cell-extinction]
lean:
statement_sha: a833726515300b88
---

## Statement

In the setting of [[S3970]], let $\rho:=\rho_{\mathrm{eff}}(T)$.

1. If $\rho=0$, then $(C_T^H\setminus U_{\le T_*})\cap\Lambda_k=\emptyset$.
2. If $\rho=1$, write $g_T^H=\hat c\,\tau_{l_*}$ on $A_T$ with $l_*\in T$, $\hat c\ne0$ ([[S3972]]). Then $g_T^H$ has no zero on $A_T$ and $(C_T^H\setminus U_{\le T_*})\setminus\Lambda_k=\emptyset$.
3. If $\rho=1$ and $\hat c\notin\mu_4$, then $C_T^H\setminus U_{\le T_*}=\emptyset$, that is, $A_T\setminus U_{\le T_*}\subseteq U_T^H$. This applies whenever a phantom-reduced set on $A_T$ is a singleton $\{l_*\}$ with $c_{l_*}\notin\mu_4$.

## Description

Clauses (1), (2a, first sentence) and (2b) of [[S3161]], which were true. Compare $g_T^H$ with [[S2621]](1), which gives the value $\mathbf 1_{\Lambda_k}$ on $C_T^H\setminus U_{\le T_*}$. The condition $\hat c\in\mu_4$ does not depend on the choice of $l_*$, since two proportional phases differ by a constant in $\mu_4$. For a singleton core, $\hat c=c_{l_*}$ by [[S3971]](3); in particular any $l_*$ with $e_{l_*}\ge1$ qualifies.

S3161(2c), the zero-degree Kraft law, needs no successor: it is [[S3163]](3) at $\rho=1$, where $\psi_{\mathrm{rel}}(1)=0$.

What failed in S3161 is the deep part of clause (3); see [[S3978]].

## Evidence

Route 44 Theorem 2.1(1), (2a), (2b) and proof. Checked by referee R17.

## History

- 2026-10-30 created in round 35 by agent W2-J as successor of the true clauses of S3161(1), (2).
- 2026-10-31 round 37 referee (`attacks/round37-referee/referee-R30.md`): Correct. All three clauses follow from S2621(1) with $\tau_l \in \mu_4$. The last sentence of (3) holds by S3971(3): $\hat c / c_{l_*} \in \mu_4$ whatever $l_*$ S3972 picks. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
