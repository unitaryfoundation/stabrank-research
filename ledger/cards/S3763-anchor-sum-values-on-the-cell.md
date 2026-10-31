---
id: S3763
aliases: [S3763]
kind: lemma
title: value of the anchor sum at punctured-cell points of a parity sub-hull
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2621, S3760, S3761, S3762]
related: [S2981, S3380, S3562]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-21]
referees: [attacks/round36-referee/referee-N46.md]
superseded_by:
tags: [project-b, parity-sub-hull, anchor-difference]
statement_sha: 890c0eff6c560655
---

## Statement

In the setting of [[S3762]], for every $x\in F_*(T,a)\cap(C_T^H\setminus U_{\le T_*})$,
$$2\sum_{j=2}^m\hat q_{1j}(x)\,c_{l_j}\,\zeta_{1j}^*=\eta_0-\overline{\tau_{l_1}(x)}\,\mathbf 1_{\Lambda_k}(x)\in R.$$

## Description

The "Moreover" sentence of route 35 Theorem 2.1(1): substitute $g_T^H(x)=\mathbf 1_{\Lambda_k}(x)$ from [[S2621]](1) into [[S3762]]. Both terms on the right lie in $\mu_4\cup\{0\}\subset R$, whatever the $c_l$ are.

At $x\in\Omega_{T,a}^\circ$ this reads $\sum_j\hat q_{1j}(x)c_{l_j}\zeta_{1j}^*=\frac12(\overline{\tau_{l_1}(x_0)}-\overline{\tau_{l_1}(x)})$, the nullvector law of S3380(2) and S3562(2), with the corrected $\hat q_{1j}$ of [[S3761]]. Off the layer it reads $\frac12\eta_0$.

## Evidence

`attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 2.1(1), line 132.

## History

- 2026-10-30 created in round 35 by agent recard-35.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N46.md`): Correct. Solve S3762 for the sum, substitute $g_T^H=\mathbf 1_{\Lambda_k}$ from S2621(1). Right side lies in $\mu_4\cup\{0\}-\mu_4\subset\mathbb Z[i]\subset R$. |
