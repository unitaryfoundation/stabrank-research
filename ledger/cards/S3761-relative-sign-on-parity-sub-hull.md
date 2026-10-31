---
id: S3761
aliases: [S3761]
kind: lemma
title: relative phase on a parity sub-hull is an anchored quadratic sign
status: refereed
priority: normal
date: 2026-10-30
round: attacks/round35-repair
uses: [S2620, S3760]
related: [S2981, S3380, S3562]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md#thm-21]
referees: [attacks/round36-referee/referee-N19.md]
superseded_by:
tags: [project-b, parity-sub-hull, anchor-difference]
statement_sha: 5fb97e5fd3adbf11
---

## Statement

In the setting of [[S3760]], let $T$ be active, $\Omega_{T,a}^\circ\ne\emptyset$, $x_0\in\Omega_{T,a}^\circ$, $2\le j\le m$. Then $\lambda_{l_j}\oplus\lambda_{l_1}\equiv a_j$ on $F_*(T,a)$, and there is a unique function $\hat q_{1j}:F_*(T,a)\to\{0,1\}$ with
$$\overline{\tau_{l_1}(x)}\,\tau_{l_j}(x)=(-1)^{\hat q_{1j}(x)}\,\zeta_{1j}^*\qquad\forall x\in F_*(T,a).$$
Moreover $\hat q_{1j}(x_0)=0$, $\deg_{\mathbb F_2}\hat q_{1j}\le2$, and
$$\hat q_{1j}=(q_{l_j}\oplus q_{l_1})\oplus(q_{l_j}\oplus q_{l_1})(x_0)\oplus a_j\bigl(\lambda_{l_1}\oplus\lambda_{l_1}(x_0)\bigr).$$

## Description

First half of route 35 Theorem 2.1(1). The map $\lambda_{l_j}\oplus\lambda_{l_1}$ is affine on $A_T$ and constant on $\Omega_{T,a}^\circ$, so its level set is a flat containing the stratum, hence the hull. On that flat $i^{\lambda_{l_j}-\lambda_{l_1}}=i^{a_j}(-1)^{a_j\lambda_{l_1}}$ (check $a_j=1$, $\lambda_{l_1}=0,1$), so $\overline{\tau_{l_1}}\tau_{l_j}$ is a constant times $(-1)^{q_{l_j}\oplus q_{l_1}\oplus a_j\lambda_{l_1}}$. Divide by its value at $x_0$. Uniqueness is immediate since $\pm\zeta_{1j}^*$ are distinct.

What changed from [[S2981]]: that card defines $\hat q_{1j}$ by the explicit formula without the term $a_j(\lambda_{l_1}\oplus\lambda_{l_1}(x_0))$, which is wrong at $a_j=1$ (example E2 of the report). The route defines $\hat q_{1j}$ by the relation, as here. The explicit formula above is the route's definition written out.

The bit does not vanish in general, even on shallow cells: see example E1 of the report, against the sealed S2981 clause $\hat q_{1j}\equiv0$ on $A_T$.

This lemma is what a proof on a reduced index set needs. If $g_T^H=\sum_{l\in I}b_l\tau_l$ on $F_*(T,a)$ for some $I\subseteq T$ with $l_1\in I$ and any coefficients $b_l$, then $\overline{\tau_{l_1}}g_T^H=\sum_{l\in I}b_l(1-2\hat q_{1l})\zeta_{1l}^*$ with $\zeta_{11}^*:=1$, $\hat q_{11}:=0$, and evaluating at $x_0$ gives the anchor difference form of [[S3762]] over $I$. That is the form S3380 uses.

## Evidence

- `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`, Theorem 2.1(1) and its proof, line 158.
- `attacks/round35-repair/recard-35-report.md`, section 1 (examples E1, E2).

## History

- 2026-10-30 created in round 35 by agent recard-35, successor of the relative-sign part of S2981(1).
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N19.md`): Minor. Route asserts the sign and degree without deriving them, and the explicit formula is absent. Repaired by $i^{\lambda_{l_j}-\lambda_{l_1}}=i^{a_j}(-1)^{a_j\lambda_{l_1}}$ on the flat, checked at both parities. All clauses
