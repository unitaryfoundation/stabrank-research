---
id: S3664
aliases: [S3664]
kind: theorem
title: Pair reduction and effective depth matching on Type 2+2 and Type 4 deep 4-cells
status: refereed
priority: archived
date: 2026-10-30
round: attacks/round35-repair
uses: [S2240, S2342, S2680, S2940, S2952]
assumes: []
concludes: []
related: [S3327, S2683, S3089]
proofs: [attacks/round35-repair/succ-04-note.md#sec-3, attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md#thm-31]
referees: [attacks/round36-referee/referee-N21.md]
superseded_by:
tags: [round35, unit-pivot, 4-cell, type-2plus2, type-4, pair-reduction]
lean:
statement_sha: 229323fcd85fa23d
---

## Statement

In the $\varpi^3$-normalized setting of S2680 at shallow cutoff $e_{\mathrm{sh}} \ge 0$, let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be of Type $(2+2)$ ($e_1 = e_2 > e_3 = e_4 \ge e_{\mathrm{sh}} + 1$, $e_1 \ge e_{\mathrm{sh}} + 3$, $\delta := e_1 - e_3$) or of Type $(4)$ ($e_1 = \dots = e_4 \ge e_{\mathrm{sh}} + 3$). For $b = (\zeta_1, \zeta_2) \in \mu_4^2$ let $\Omega_{T,b}^\circ := \{x \in \Omega_T^\circ : \tau_{l_2}(x) = \zeta_1\tau_{l_1}(x),\ \tau_{l_4}(x) = \zeta_2\tau_{l_3}(x)\}$, $c_{12} := c_{l_1} + \zeta_1 c_{l_2}$, $c_{34} := c_{l_3} + \zeta_2 c_{l_4}$, and $e_{\mathrm{eff}}(b) := \max(-v_\varpi(c_{12}), -v_\varpi(c_{34}))$. If $\Omega_{T,b}^\circ \ne \emptyset$:

1. $c_{12}\tau_{l_1}(x) + c_{34}\tau_{l_3}(x) = \sum_{j=1}^4 c_{l_j}\tau_{l_j}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for every $x \in \Omega_{T,b}^\circ$.
2. Either $e_{\mathrm{eff}}(b) \le e_{\mathrm{sh}}$, and then $\zeta_1 = -1$, $l_1 \equiv_{\mathrm{sh}} l_2$, and if $e_3 \ge e_{\mathrm{sh}} + 3$ also $\zeta_2 = -1$, $l_3 \equiv_{\mathrm{sh}} l_4$; or $e_{\mathrm{eff}}(b) \ge e_{\mathrm{sh}} + 1$ and $v_\varpi(c_{12}) = v_\varpi(c_{34}) = -e_{\mathrm{eff}}(b)$.
3. In Type $(2+2)$: if $\delta \ge 2$ then $\zeta_1 = -1$. If $\delta = 1$ then $\zeta_1 \in \{\pm 1\}$; $\zeta_1 = +1$ forces $\zeta_2 \in \{\pm i\}$ and $e_{\mathrm{eff}}(b) = e_3 - 1$; and $\zeta_1 = -1$ with $e_{\mathrm{eff}}(b) \ge e_{\mathrm{sh}} + 1$ forces $\zeta_2 \in \{\pm 1\}$.
4. In Type $(4)$: $\zeta_1 \in \{\pm i\}$ if and only if $\zeta_2 \in \{\pm i\}$, and $\zeta_1 = +1$ if and only if $\zeta_2 = +1$.

## Description

Corrected form of route 04 Theorem 3.1(1), successor of S3327 clauses 1, 2 and 4. All 16 atoms are kept: the slices partition $\Omega_T^\circ$. S3327 indexed branches by $\{1,2\}^2$, covering 4 of the 16 atoms. The hypothesis on Type $(2+2)$ allows $e_3 = e_4 \in \{e_{\mathrm{sh}} + 1, e_{\mathrm{sh}} + 2\}$, as in the route; S3327 had $e_3 \ge e_{\mathrm{sh}} + 3$.

Proof: part 1 is S2240(1). Part 2 is the ultrametric inequality together with the depths $e - 1$, $e - 2$, at most $e - 3$ of $c_a + \zeta c_b$ for $\zeta = \pm i, +1, -1$ at common depth $e$. Parts 3 and 4 compare these depths with the matching in part 2, using $-v_\varpi(c_{34}) \le e_3 - 1$.

## Evidence

- `attacks/round35-repair/succ-04-note.md`, section 3.
- Route 04, Theorem 3.1(1), which cites S2683(2)-(3) for the same conclusions.

## History

- 2026-10-30 created in round 35 by agent succ-04, successor of S3327.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N21.md`): Correct. All four clauses re-derived from S2240(1), pair depths $e - 1$, $e - 2$, at most $e - 3$, and matching; every case split is exhaustive and the ranges are the sealed ones. |
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
