---
id: S3762
aliases: [S3762]
kind: theorem
title: universal in-layer anchor difference formula on parity sub-hulls
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2621, S3760, S3761]
related: [S2981, S3380, S3460, S3562]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-21]
referees: [attacks/round36-referee/referee-N19.md]
superseded_by:
tags: [project-b, parity-sub-hull, anchor-difference]
statement_sha: 896ba9e216bc7f4e
---

## Statement

In the setting of [[S3760]], let $T$ be active, $\Omega_{T,a}^\circ\ne\emptyset$, $x_0\in\Omega_{T,a}^\circ$, and let $\hat q_{1j}$ be the functions of [[S3761]]. Then for every $x\in F_*(T,a)$, reading $\hat q_{1j}(x)\in\{0,1\}\subset\mathbb Z$,
$$\overline{\tau_{l_1}(x)}\,g_T^H(x)=\eta_0-2\sum_{j=2}^m\hat q_{1j}(x)\,c_{l_j}\,\zeta_{1j}^*.$$

## Description

Route 35 Theorem 2.1(1), the displayed identity. Coefficients are arbitrary nonzero complex numbers. By [[S2621]](1), $g_T^H(x_0)=1$, so $c_{l_1}+\sum_{j\ge2}c_{l_j}\zeta_{1j}^*=\eta_0$. By [[S3761]], $\overline{\tau_{l_1}(x)}g_T^H(x)=c_{l_1}+\sum_{j\ge2}(1-2\hat q_{1j}(x))c_{l_j}\zeta_{1j}^*$. Subtract. The anchor equation eliminates $c_{l_1}$.

What changed from [[S2981]]: the identity is the same, with $\hat q_{1j}$ taken from [[S3761]] (see the correction there). The sealed consequence $D_T^*\le3m-4$ is not part of this card; it is S3775, and the route proves only $3(m-1)$. The degree on a parity sub-hull is S3764.

## Evidence

- `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 2.1(1), proof at lines 158-161.
- `scripts/r31_35_codim2_hull_kraft_check.py`, Test 3, compares the two sides atom by atom on the sampled coefficient sets (route section 7). Not re-run in round 35.

## History

- 2026-10-30 created in round 35 by agent recard-35, successor of the formula in S2981(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N19.md`): Correct. $\overline{\tau_{l_1}}\tau_{l_j}=(1-2\hat q_{1j})\zeta_{1j}^*$ plus the anchor equation from S2621(1) gives the identity. Route lines 158-161 prove exactly this, for arbitrary nonzero complex coefficients. |
