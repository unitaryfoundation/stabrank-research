---
id: S3980
aliases: [S3980]
kind: proposition
title: Unit-modulus and unit-valuation indicators have relative-phase degree and agree with the layer on the punctured cell
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2620, S2621, S3970, S3972]
assumes: []
concludes: []
related: [S3164, S3163]
proofs: [attacks/round31-argon/44-phantom-cluster-deletion-and-rank-drop.md#thm-51]
referees: [attacks/round36-referee/referee-N95.md]
superseded_by:
tags: [round35, Dicke, unit-modulus-indicator, reed-muller]
lean:
statement_sha: 3bc3f8ac6fdec421
---

## Statement

In the setting of [[S3970]], let $g_T^H\not\equiv0$ on $A_T$, $\rho:=\rho_{\mathrm{eff}}(T)$, $d:=\dim A_T$, let $I(T):=I_{A_T}(T)$ be as in [[S3972]], and put $D_{\mathrm{rel}}(T):=2(\rho-1)+r_{\lambda,\mathrm{rel}}(I(T))$ with $r_{\lambda,\mathrm{rel}}$ as in [[S2620]] for the family $I(T)$. Then $P_T^{\in\mu_4}$, and $P_T^{\in R^\times}$ when all $c_l\in\mathbb Q(i)^\times$, are $\mathbb F_2$-polynomials on $A_T$ of degree at most $D_{\mathrm{rel}}(T)\le3(\rho-1)$, and both equal $\mathbf 1_{\Lambda_k}$ on $C_T^H\setminus U_{\le T_*}$. If $(C_T^H\setminus U_{\le T_*})\cap\Lambda_k\ne\emptyset$, then $|\mathrm{supp}_{A_T}(P_T^{\in\mu_4})|\ge2^{d-D_{\mathrm{rel}}(T)}$.

## Description

Clause (1) of [[S3164]], true; only the last sentence of clause (3) was overclaimed. Apply [[S2620]](1),(3) to the expansion of [[S3972]], with $\mathcal S=\mu_4$ and $\mathcal S=R^\times$, both $\mu_4$-invariant. On the punctured cell $g_T^H\in\{0,1\}$ by [[S2621]](1). The chain continues to $3(|T_{\mathrm{red}}|-1)$ by [[S3973]].

The proof used $I(T)\subseteq T_{\mathrm{red}}$ nowhere: $I(T)\subseteq T$ suffices. When $g_T^H\equiv0$ both indicators vanish identically.

## Evidence

Route 44 Theorem 5.1(1) and proof. Checked by referee R18.

## History

- 2026-10-30 created in round 35 by agent W2-J as successor of S3164(1).
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N95.md`): Correct. S3972 gives an independent family of size $\rho\ge1$; S2620(1),(3) with $\mathcal S=\mu_4,R^\times$ give degree and support; S2621(1) gives agreement on the punctured cell. Only $I(T)\subseteq T$ is used. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
