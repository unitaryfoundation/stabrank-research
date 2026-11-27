---
id: S2952
aliases: [S2952]
slug: spanning-tree-component-collapse-inside-equi-valuation-4cells
kind: theorem
title: Congruence-class pair-web upgrade and exact zero-residual absorption of paired deep 4-cells
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2240, S2241, S2342, S2343, S2940, S2941, S2943, S2400, S4122]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md]
referees: [attacks/round35-repair/referee-R09.md]
tags: [congruence-class-exchange, pair-web, zero-residual, deep-4-cell, 2plus2-hierarchy, round31, wave3]
statement_sha: 7accf3ffbf3e534b
---

## Statement

In the $\varpi^3$-normalized setting of `S2342`–`S2343`, let $H_{\ge e_{\mathrm{sh}}+3} := \{l \in H_{\mathrm{deep}} : e_l \ge e_{\mathrm{sh}} + 3\}$ and define on $H_{\ge e_{\mathrm{sh}}+3}$ the shallow-congruence equivalence relation
$$l \equiv_{\mathrm{sh}} l' \quad \Longleftrightarrow \quad c_l - c_{l'} \in \varpi^{-e_{\mathrm{sh}}} R.$$
For each equivalence class $\mathcal{C} \subseteq H_{\ge e_{\mathrm{sh}}+3}$ of $\equiv_{\mathrm{sh}}$, choose a single root representative $l_0(\mathcal{C}) \in \mathcal{C}$, and define the congruence-class pair-web coefficients
$$\tilde{c}_l := \begin{cases} c_l - c_{l_0(\mathcal{C})} & \text{if } l \in \mathcal{C} \subseteq H_{\ge e_{\mathrm{sh}}+3}, \\ c_l & \text{if } l \in H_{\mathrm{deep}} \setminus H_{\ge e_{\mathrm{sh}}+3} \ \ (e_l \in \{e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2\}). \end{cases}$$
Let $\widetilde{G}_H^{(2)}(x) := \sum_{l \in H_{\mathrm{sh}}} c_l s_l(x) + \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l s_l(x)$. Then:

1. (**Strict strengthening of `S2343` with universal congruence-class difference preservation**) Every $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ (with $\tilde{c}_l \in \varpi^{-e_{\mathrm{sh}}} R$ for all $l \in H_{\ge e_{\mathrm{sh}}+3}$), $\widetilde{G}_H^{(2)}(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathrm{Ov}_3(H_{\mathrm{deep}}))$, and for every pair $l, l' \in H_{\ge e_{\mathrm{sh}}+3}$ satisfying $c_l - c_{l'} \in \varpi^{-e_{\mathrm{sh}}} R$ (whether or not $\{l, l'\}$ is a 2-cell edge in $\Gamma_2^{\mathrm{deep}}$):
   $$\tilde{c}_l - \tilde{c}_{l'} = c_l - c_{l'} \in \varpi^{-e_{\mathrm{sh}}} R.$$

2. (**Exact zero-residual absorption of all coherent-leader Type $(2+2)$ 4-cells with gap $\delta \ge 2$**) Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be any realized Type $(2+2)$ 4-cell ($e_1 = e_2 > e_3 = e_4 \ge e_{\mathrm{sh}} + 1$) with gap $\delta = e_1 - e_3 \ge 2$ and $l_1 \equiv_{\mathrm{sh}} l_2$ ($c_{l_1} - c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R$). Then at every point $x \in \Omega_T^\circ$:
   $$\widetilde{G}_H^{(2)}(x) = t_{\mathrm{sh}}^H(x) + \sum_{l \in T} \tilde{c}_l \tau_l(x) = t_{\mathrm{sh}}^H(x) + \sum_{l \in T} c_l \tau_l(x) = \mathbf{1}_{\Lambda_k}(x) \qquad \forall x \in \Omega_T^\circ.$$
   Consequently, the 4-cell residual correction $\tilde{h}_{T,a}$ is identically zero on $\Omega_T^\circ$, and $\Omega_T^\circ$ is completely absorbed by the 1-flat pair-web $\widetilde{G}_H^{(2)}$ with zero 4-cell pieces added (eliminating both high-dimension and low-dimension such 4-cells at zero cost).

3. (**Exact zero-residual absorption of paired equi-valuation Type $(4)$ 4-cells**) For any Type $(4)$ 4-cell $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ ($e_1 = e_2 = e_3 = e_4$) and parity fibre $\Omega_{T,a}^\circ$ on which $\tau_{l_2} = -\tau_{l_1}$, $\tau_{l_4} = -\tau_{l_3}$, $l_1 \equiv_{\mathrm{sh}} l_2$, and $l_3 \equiv_{\mathrm{sh}} l_4$, we have $\widetilde{G}_H^{(2)}(x) = \mathbf{1}_{\Lambda_k}(x)$ identically on $\Omega_{T,a}^\circ$ with zero 4-cell correction.

## Description

Upgrades the spanning-tree pair-web exchange of `S2343` by choosing one root $l_0(\mathcal{C})$ per congruence class of $c_l \pmod{\varpi^{-e_{\mathrm{sh}}} R}$ in $H_{\ge e_{\mathrm{sh}}+3}$ rather than one root per connected component of $\Gamma_2^{\mathrm{deep}}$. Because `S2683`(3b) forces $\tau_{l_2} = -\tau_{l_1}$, $\tau_{l_4} = -\tau_{l_3}$, and $c_{l_3} - c_{l_4} \in \varpi^{-e_{\mathrm{sh}}} R$ on every Type $(2+2)$ 4-cell with $\delta \ge 2$ and $l_1 \equiv_{\mathrm{sh}} l_2$, both pairs automatically preserve their exact difference $\tilde{c}_l - \tilde{c}_{l'} = c_l - c_{l'}$, so $\widetilde{G}_H^{(2)}$ matches $\mathbf{1}_{\Lambda_k}$ on $\Omega_T^\circ$ with zero 4-cell pieces added even when $\dim F_*(T,a) \le T_*$.

## Evidence

Proved in `attacks/round31-argon/33-zero-crosstalk-4cell-extension-k5-k7.md` (Section 6, Theorem 6.3) and verified in `scripts/r31_33_zero_crosstalk_4cell_verify.py`.

## History

- 2026-10-22: Created in Round 31 Wave 3 by Agent 33.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R09.md`): Minor. All clauses recomputed from `S2342`, `S2344`(1), `S2683`(3b). Repair: $\tilde{h}_{T,a}$ means the residual against $\widetilde{G}_H^{(2)}$ alone, not `S2941`'s high-hull object with 3-cell baseline. |
- 2026-10-30 attacks/round35-repair/W3-A-report.md: the proof needs the even-leader law only (R09), which is S2400(1).
- 2026-10-30 Round 36: needs S2683 (3b) on $\Omega_T^\circ$ only, which stands; re-pointed to S4122; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
