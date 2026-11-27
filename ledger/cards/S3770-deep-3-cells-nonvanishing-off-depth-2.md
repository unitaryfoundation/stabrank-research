---
id: S3770
aliases: [S3770]
kind: theorem
title: full nonvanishing on parity sub-hulls of active deep 3-cells with depths other than 2
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S3760, S3761, S3762]
related: [S2401, S2981, S3382, S3460]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-21]
referees: [attacks/round36-referee/referee-N19.md]
superseded_by:
tags: [project-b, deep-cells, parity-sub-hull]
statement_sha: b6b77851ebc8c205
---

## Statement

In the setting of [[S3762]], let $m=3$, $c_{l_j}\in\mathbb Q(i)$, $e_1=e_2>e_3\ge1$, $e_1\ne2$, $e_3\ne2$. Then $g_T^H(x)\ne0$ for every $x\in F_*(T,a)$, so $P_T^{\ne0}|_{F_*(T,a)}\equiv1$ and $D_T^*(a)=0$.

## Description

Route 35 Theorem 2.1(4)(a). By [[S3762]], $\overline{\tau_{l_1}}g_T^H$ takes the values $\Theta(q_{12},q_{13})=\eta_0-2q_{12}c_{l_2}\zeta_{12}^*-2q_{13}c_{l_3}\zeta_{13}^*$. Under the hypotheses $e_1\ge3$ and $e_3=1$ or $e_3\ge3$, so the valuations $0$, $2-e_1$, $2-e_3$ are pairwise distinct. Each $\Theta$ has a unique term of least valuation, hence is nonzero.

The hypothesis $e_1=e_2>e_3\ge1$ is taken from the route as stated. [[S2401]](1) says that an active cell with all depths $\ge1$ has this pattern.

What changed from [[S2981]]: same conclusion. The sealed claim that the sums lie in $\mathbb Z[\zeta_{2^{e_1+2}}]$ is dropped, since $\Theta$ has denominators. The sealed clause for $e_1>e_2\ge e_3$ is dropped: it is vacuous for an active cell with $e_1\ge1$, and its field-extension justification is wrong (report section 1).

Off the layer: [[S3766]] with $Z=F_*(T,a)$.

## Evidence

- `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 2.1(4)(a), proof at line 168.
- `scripts/r31_35_codim2_hull_kraft_check.py`, Test 3B, $5760$ non-exceptional configurations (route section 7). Not re-run in round 35.

## History

- 2026-10-30 created in round 35 by agent recard-35, successor of the $e_1=e_2>e_3$ clause of S2981(2).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N19.md`): Correct. Hypotheses force $e_1\ge3$ and $e_3=1$ or $e_3\ge3$, so $0$, $2-e_1$, $2-e_3$ are pairwise distinct and each $\Theta$ has a unique least term. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
