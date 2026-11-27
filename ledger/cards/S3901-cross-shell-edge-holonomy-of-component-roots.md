---
id: S3901
aliases: [S3901]
kind: lemma
title: Cross-shell edge holonomy of component roots at gap 1 and 2
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2880, S3750, S3900, S3923]
assumes: []
concludes: []
related: [S3062, S3085, S3693]
proofs: [attacks/round35-repair/W2-G-note.md#sec-1, attacks/round31-argon/39-symplectic-isotropy-tree-code-merging.md]
referees: [attacks/round36-referee/referee-N24.md]
superseded_by:
tags: [2-adic, spanning-forest, cross-shell, 3-cell, successor]
lean:
statement_sha: 446d6983262106f8
---

## Statement

In the setting of S2880, with $\varpi^3$-normalized pieces, let $\mathcal K,\mathcal K_3$ be components of $\widehat\Gamma_2^{\mathrm{deep}}$ of depths $e_{\mathcal K}$, $e_{\mathcal K_3}$ with $e_{\mathcal K}-e_{\mathcal K_3}=\delta\in\{1,2\}$ and roots $r_{\mathcal K},r_{\mathcal K_3}$. Suppose $l_1\ne l_2\in\mathcal K$ and $l_3\in\mathcal K_3$ satisfy $C_{\{l_1,l_2,l_3\}}^{\mathrm{deep}}\setminus U_{\le T_*}\ne\emptyset$. Then
$$c_{r_{\mathcal K_3}}-\varpi^\delta c_{r_{\mathcal K}}\in\varpi^{-(e_{\mathrm{sh}}+2)}R.$$
If instead $\mathcal K,\mathcal K_3$ are components of the 2-cell graph $G_2$ of S2342(3) lying in $H_{\ge e_{\mathrm{sh}}+3}$, with the same hypotheses on $\delta$ and $l_1,l_2,l_3$, the difference lies in $\varpi^{-e_{\mathrm{sh}}}R$.

## Description

Successor of S3062, stating route 39 Theorem 2.2(1).

What was wrong with S3062. Its $\mathcal G_2(k)$, $\Delta_e$ and path formula are in neither S2621, S2622 nor the route. The two-value collapse ignores point-dependent phases, and "$\tilde c_m=0$" empties clause 1 (R13).

What changed. A congruence on one edge, on the route's own objects. The route's proof applies its Theorem 2.1(2) with $e_{\mathrm{sh}}+2$ in place of $e_{\mathrm{sh}}$, which needs $e_3\ge e_{\mathrm{sh}}+5$ and $\eta$ of the coherent case. The range $e_3\in\{e_{\mathrm{sh}}+3,e_{\mathrm{sh}}+4\}$ is covered here by a direct computation: when $\eta$ differs from its coherent value, $r_{l_1}-r_{l_2}$ has small valuation, which bounds $e_{\mathcal K}$, and the error stays in $\varpi^{-(e_{\mathrm{sh}}+2)}R$.

A chain of these congruences does not give a bound along an ascent: see S3902.

## Evidence

Note `attacks/round35-repair/W2-G-note.md`, section 1. No computation.

## History

- 2026-10-30 created in round 35 by agent W2-G. Successor of S3062, clause on holonomy.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N24.md`): Correct. $\theta=\bar\eta(1+\zeta)+\varpi^\delta$ recomputed; each nonzero case bounds $e$ through $v(c_{l_1}-c_{l_2})$. Second clause is S3900 plus S2342(3). |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
