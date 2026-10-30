---
id: S3351
title: Ambient Relative-Phase 4-Cell and 5-Cell Zero-Crosstalk Pruning
kind: theorem
status: refuted
referees: []
priority: high
tags: [gaussian-integers, zero-crosstalk, ambient-pruning, 4-overlap, 5-overlap, spanning-forest]
uses: [S2680, S2683, S2860, S2941, S2943, S3060, S3061, S3062, S3346, S3348, S3350]
related: [S0023, S0045, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3693
statement_sha: 13c6f866aa814090
---

## Statement

Let $T_m = \{l_1, \dots, l_m\} \in \binom{H_{\mathrm{deep}}}{m}$ ($m \in \{3, 4\}$) be an $m$-tuple on which a locked phase atom $Q_{T_m}(\boldsymbol{\zeta}) \subseteq A_{T_m}$ satisfies the cross-shell coefficient lock $\sum_{j=1}^m \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$. Define the **ambient relative-phase subflats** inside the pairwise intersections $A_{l_1 l_j} := A_{l_1} \cap A_{l_j}$ ($2 \le j \le m$):
$$
B_{l_1 l_j}(\zeta_j) := \left\{ x \in A_{l_1} \cap A_{l_j} : u_{l_j}(x) \equiv \zeta_j u_{l_1}(x) \pmod{\varpi^{e_j - e_{\mathrm{sh}}}} \right\}.
$$
Then:

1. **$1$-Flat Structure on Pairwise Isotropic Subspaces:** Whenever the pair $\{l_1, l_j\}$ is isotropic on $A_{l_1 l_j}$ at the required depth (in particular, whenever $e_j - e_{\mathrm{sh}} = 1$, where $B_{l_1 l_j}(\zeta_j) = A_{l_1 l_j}$ is the full pairwise intersection, or whenever $e_j - e_{\mathrm{sh}} = 2$ and $\ell_{1j}$ is affine-linear on $A_{l_1 l_j}$), each $B_{l_1 l_j}(\zeta_j)$ is a union of $O(1)$ exact $1$-flats contained inside $A_{l_1} \cap A_{l_j}$.

2. **Exact Zero Crosstalk Outside $A_{l_1}$:** Because $B_{l_1 l_j}(\zeta_j) \subseteq A_{l_1} \cap A_{l_j}$, subtracting the indicator $\sum_{j=2}^m c_{l_j} \mathbf{1}_{B_{l_1 l_j}(\zeta_j)}(x)$ from $\sum_{l \in H_{\mathrm{deep}}} c_l \mathbf{1}_{A_l}(x)$ has **zero support outside $A_{l_1}$**, and for each $2 \le j \le m$ has **zero support outside $A_{l_1} \cap A_{l_j}$**. Thus it introduces **zero crosstalk** onto any pure $1$-cell $\Omega_{\{l\}}^\circ$, onto any pure $2$-cell $\Omega_{\{l, l'\}}^\circ$ not containing $l_1$, and onto any $m'$-cell disjoint from $l_1$.

3. **Simultaneous $3$-Cell and $4$-Cell Pruning without $4$-Way Intersection Flats:** When the $2$-cell pairwise surgery along the star rooted at $l_1$ replaces $c_{l_j} \mathbf{1}_{A_{l_j}}$ by $c_{l_j}(\mathbf{1}_{A_{l_j}} - \mathbf{1}_{B_{l_1 l_j}(\zeta_j)})$ for all $2 \le j \le m$ and adjusts $c_{l_1} \mathbf{1}_{A_{l_1}}$ on $\bigcap_{j=2}^m B_{l_1 l_j}(\zeta_j)$ by $\left(\sum_{j=1}^m \zeta_j c_{l_j}\right) \mathbf{1}_{\bigcap_{j=2}^m B_{l_1 l_j}(\zeta_j)}$, the coefficient lock $\sum_{j=1}^m \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$ makes the adjustment term on $\bigcap_{j=2}^m B_{l_1 l_j}(\zeta_j) = Q_{T_m}(\boldsymbol{\zeta})$ **identically zero modulo $\varpi^{-e_{\mathrm{sh}}} R$**! Consequently, **no $3$-way flat $A_{123}$ (for $m=3$) and no $4$-way flat $A_{1234}$ (for $m=4$) is ever needed in the $1$-flat decomposition**: the pairwise $2$-flats $B_{l_1 l_j}(\zeta_j)$ alone absorb $100\%$ of the deep sum on $Q_{T_m}(\boldsymbol{\zeta})$!

## Proof Summary

On $Q_{T_m}(\boldsymbol{\zeta}) = \bigcap_{j=2}^m B_{l_1 l_j}(\zeta_j)$, every $j \in \{2, \dots, m\}$ satisfies $\mathbf{1}_{A_{l_j}}(x) - \mathbf{1}_{B_{l_1 l_j}(\zeta_j)}(x) = 0$ and $u_{l_j}(x) \equiv \zeta_j u_{l_1}(x) \pmod{\varpi^{e_j - e_{\mathrm{sh}}}}$. Adding and subtracting $\sum_{j=2}^m c_{l_j} u_{l_j}(x) \mathbf{1}_{B_{l_1 l_j}(\zeta_j)}(x)$ inside $\sum_{j=1}^m c_{l_j} u_{l_j}(x) \mathbf{1}_{A_{l_j}}(x)$ cancels all $j \ge 2$ terms on $Q_{T_m}(\boldsymbol{\zeta})$ and leaves $u_{l_1}(x)\left(c_{l_1} + \sum_{j=2}^m \zeta_j c_{l_j}\right) \in \varpi^{-e_{\mathrm{sh}}} R$ on $A_{l_1} \cap Q_{T_m}(\boldsymbol{\zeta})$, which is absorbed directly into the shallow remainder without creating any $m$-way intersection flat $A_{T_m}$.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): surgery creates crosstalk on pure 2-cells inside $B_{l_1l_j}\setminus Q$; "1-flat" undefined

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-05b-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-05b-report.md: crosstalk on $B_{l_1l_j}\setminus Q$ and a deep term on $Q$, both realised; clauses 1, 2 true and unused.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2955 in uses with no mention in the text, likely drop.
