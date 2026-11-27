---
id: S3768
aliases: [S3768]
kind: theorem
title: full-hull nonvanishing on active deep 2-cells of depth at least 3
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3760, S3761, S3762, S3767]
related: [S2981, S3460]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-21]
referees: [attacks/round36-referee/referee-N19.md]
superseded_by:
tags: [project-b, deep-cells, parity-sub-hull]
statement_sha: c1d2976308457646
---

## Statement

In the setting of [[S3767]], suppose $e_1\ge3$. Then $g_T^H(x)\ne0$ for every $x\in F_*(T)$, so $P_T^{\ne0}|_{F_*(T)}\equiv1$ and $D_T^*=0$.

## Description

Route 35 Theorem 2.1(3). By [[S3767]], $F_*(T)$ is one parity sub-hull, and by [[S3762]], $\overline{\tau_{l_1}}g_T^H=\eta_0-2\hat q_{12}c_{l_2}\zeta_{12}^*$, of valuation $0$ when $\hat q_{12}=0$ and $2-e_1\le-1$ when $\hat q_{12}=1$.

At $e_1=2$ the two terms can cancel, and at $e_1=1$ the cell is shallow ([[S3765]]). The route's alternative hypothesis $c_{l_2}\ne\frac12\overline{\zeta_{12}^*}\eta_0$ is a restatement of nonvanishing at $\hat q_{12}=1$.

What changed from [[S2981]]: same conclusion. The sealed parenthesis "the only vanishing shift $\zeta_{12}^*=-c_{l_1}/c_{l_2}=-1$" is wrong: vanishing at $\hat q_{12}=1$ means $\zeta_{12}^*=c_{l_1}/c_{l_2}$, and nothing forces $-1$. The valuation argument replaces it.

Off the layer: [[S3766]] with $Z=F_*(T)$ gives $F_*(T)\setminus(\Lambda_k\cup U_{\le T_*})\subseteq\mathrm{Ov}_3(H)$.

## Evidence

- `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 2.1(3), proof at line 165.
- `scripts/r31_35_codim2_hull_kraft_check.py`, Test 3A, $e_1\in[3,7]$ (route section 7). Not re-run in round 35.

## History

- 2026-10-30 created in round 35 by agent recard-35, successor of the deep 2-cell clause of S2981(2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N19.md`): Correct. One sub-hull by S3767. S3762 gives value $\eta_0$ at $\hat q_{12}=0$ and valuation $2-e_1\le-1$ at $\hat q_{12}=1$; neither is zero. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
