---
id: S3765
aliases: [S3765]
kind: theorem
title: full nonvanishing on parity sub-hulls of shallow cells of any size
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3760, S3761, S3762]
related: [S2981, S3460]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-21]
referees: [attacks/round36-referee/referee-N19.md]
superseded_by:
tags: [project-b, parity-sub-hull, shallow-cells]
statement_sha: 3da40269d9b12e13
---

## Statement

In the setting of [[S3762]], suppose $c_{l_j}\in\mathbb Q(i)$ and $e_j\le1$ for $2\le j\le m$. Then $\overline{\tau_{l_1}(x)}\,g_T^H(x)\equiv\eta_0\pmod{\varpi R}$ for every $x\in F_*(T,a)$. In particular $P_T^{\ne0}|_{F_*(T,a)}\equiv1$ and $D_T^*(a)=0$.

## Description

Route 35 Theorem 2.1(2). Since $v_\varpi(2)=2$, each term $2\hat q_{1j}(x)c_{l_j}\zeta_{1j}^*$ of [[S3762]] lies in $\varpi R$, and $\eta_0$ is a unit. No condition falls on $c_{l_1}$, which is eliminated. At $m=1$ the hypothesis is empty.

What changed from [[S2981]]: the sealed clause says $\hat q_{1j}\equiv0$ on $A_T$ and gets $P_T^{\ne0}\equiv1$ from that. This is false: example E1 of the report has $e_1=e_2=1$ and $\hat q_{12}\not\equiv0$ on $F_*(T,0)=A_T$. The nonvanishing comes from the congruence, not from vanishing bits; the value of $\overline{\tau_{l_1}}g_T^H$ moves inside $\eta_0+\varpi R$. The hypothesis here is weaker than the sealed $e_1\le1$: only $j\ge2$ matter.

Consequences off the layer are [[S3766]].

## Evidence

`attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 2.1(2), proof at line 163.

## History

- 2026-10-30 created in round 35 by agent recard-35, successor of the shallow clause of S2981(2), with the false $\hat q_{1j}\equiv0$ dropped.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N19.md`): Correct. Each term $2\hat q_{1j}c_{l_j}\zeta_{1j}^*$ has valuation at least $2-e_j\ge1$, so lies in $\varpi R$, and $\eta_0$ is a unit. Only $j\ge2$ matter since $c_{l_1}$ is eliminated. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
