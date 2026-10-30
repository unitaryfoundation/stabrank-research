---
id: S3356
title: Master Symplectic Isotropy and 2-3-4 Forest Slicing Theorem off Ov5
kind: theorem
status: refuted
referees: []
priority: high
tags: [gaussian-integers, symplectic-geometry, spanning-forest, lagrangian-foliation, 4-overlap, 5-overlap]
uses: [S2680, S2683, S2860, S2941, S3066, S3342, S3346, S3348, S3351, S3353, S3354, S3355, S3840, S3904, S3905]
related: [S0023, S0045, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3693
statement_sha: 797173dcb7faf6c4
---

## Statement

Fix $k \ge 3$ and let $H_{\mathrm{deep}} = \{l \in H : e_l \ge e_{\mathrm{sh}} + 1\}$ have size $M = |H_{\mathrm{deep}}|$. On the complement of the $5$-overlap locus, $\Omega_{\le 4} := \Omega \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$, the deep sum $\sum_{l \in H_{\mathrm{deep}}} c_l \mathbf{1}_{A_l}(x)$ admits a canonical symplectic-forest decomposition with the following properties:

1. **Complete Elimination of Un-Locked $2$-, $3$-, and $4$-Cell Atoms:** Every phase atom $Q_{T_m}(\boldsymbol{\zeta})$ ($m \in \{2, 3, 4\}$) whose coefficients fail the $m$-term lock $\sum_{j=1}^m \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$ has $\Omega_{T_m}^\circ \cap Q_{T_m}(\boldsymbol{\zeta}) = \emptyset$ and requires **zero** covering flats on $\Omega_{\le 4}$.

2. **Pairwise Spanning-Forest Absorption of All Locked $3$-Cells and $4$-Cells:** On every locked $3$-cell atom $Q_{T_3}(\boldsymbol{\zeta})$ ($\sum_{j=1}^3 \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$) and every locked $4$-cell atom $Q_{T_4}(\boldsymbol{\zeta})$ ($\sum_{j=1}^4 \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$), the ambient pairwise relative-phase surgery along the star $l_1 \to l_j$ ($2 \le j \le m$) of Theorem `S3351` absorbs the $m$-cell discrepancy modulo $\varpi^{-e_{\mathrm{sh}}} R$ **entirely using pairwise $2$-way subflats $B_{l_1 l_j}(\zeta_j) \subseteq A_{l_1} \cap A_{l_j}$**, introducing **zero $3$-way flats $A_{123}$ and zero $4$-way flats $A_{1234}$**.

3. **Extinction of Cross-Interference via the Universal Leapfrog:** By Theorem `S3346`, on every locked $2$-cell atom $Q_{12}(\zeta_2)$, all pure $3$-cells are extinct; on every locked $3$-cell atom $Q_{123}(\boldsymbol{\zeta})$, all pure $4$-cells are extinct (leapfrogging to $\mathrm{Ov}_5$); and on every locked $4$-cell atom $Q_{1234}(\boldsymbol{\zeta})$, all pure $5$-cells are extinct (leapfrogging to $\mathrm{Ov}_6$).

4. **Total $1$-Flat Complexity off $\mathrm{Ov}_5(H_{\mathrm{deep}})$:** Consequently, on $\Omega \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$, the entire $2$-, $3$-, and $4$-overlap hierarchy is resolved by the original $M$ deep $1$-flats $\{A_l\}_{l \in H_{\mathrm{deep}}}$ together with the Lagrangian-sliced pairwise $2$-cell subflats $\{B_{l_1 l_j}(\zeta_j)\}$ across the active edges of the locked spanning forest, at total $1$-flat cost bounded by the pairwise $2$-cell Lagrangian budget
   $$
   N_{\mathrm{flats}}(\Omega \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})) \le |H| + \sum_{\{l_1, l_2\} \in \mathcal{E}_{\mathrm{active}}} O(2^{r_{l_1 l_2}}) \le |H| + 2^{k-1} \binom{M}{2},
   $$
   with **zero** $\binom{M}{3}$ or $\binom{M}{4}$ combinatorial blow-up from pure $3$-cells or pure $4$-cells!

## Proof Summary

Combining `S3345` (which eliminates all un-locked atoms for $m \in \{2, 3, 4\}$), `S3351` (which absorbs all locked $3$-cell and $4$-cell sums modulo $\varpi^{-e_{\mathrm{sh}}} R$ via the pairwise relative-phase flats $B_{l_1 l_j}(\zeta_j)$ without creating $3$-way or $4$-way flats), `S3346` (which prevents any locked $m$-cell atom from supporting a pure $(m+1)$-cell), and `S3354` (which bounds the Lagrangian foliation of each pairwise slice $B_{l_1 l_j}(\zeta_j)$ by $O(2^{r_{l_1 l_2}}) \le 2^{k-1}$ $1$-flats) establishes that the total $1$-flat budget on $\Omega \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$ is bounded purely by the pairwise $2$-cell budget.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): uses $2^{r}\le2^{k-1}$, unjustified for $\dim A_l>T_*$

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-05b-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-05b-report.md: (1) true, now S3694, (2) false, (3) restates S3346, (4) needs $r\le k-1$, unjustified; route 6.3 has a gap on low fibres.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: S3064 re-pointed to S3904, S3905; S3065 entry dropped, nothing new survives.
