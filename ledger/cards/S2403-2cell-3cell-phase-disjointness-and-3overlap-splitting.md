---
id: S2403
aliases: [S2403]
kind: theorem
title: Phase-atom disjointness between deep 2-cells and 3-cells and 3-overlap valuation splitting on A_12 \ Q_12(zeta_12)
status: refereed
priority: archived
date: 2026-10-22
round: attacks/round31-argon
uses: [S2240, S2242, S2400, S4080]
assumes: []
concludes: []
related: [S2241, S2243, S2402, S2404, S2405]
proofs: [attacks/round31-argon/06-outside-layer-3cell-protrusion.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N01.md]
superseded_by:
tags: [phase-atom-disjointness, 2-cell, 3-cell, 3-overlap-splitting, valuation-levels, round31]
statement_sha: 60bbe094cc264e81
---

## Statement

In the setting of [[S2242]] and [[S2401]], let $l_1 \ne l_2 \in H_{\mathrm{deep}}$ have equal valuation $e_1 = e_2 \ge e_{\mathrm{sh}} + 3$ ($c_{l_j} = \varpi^{-e_1} u_j$, $u_j \in R^\times$), and let $\zeta_{12} \in \mu_4$ be the unique fourth root of unity such that $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^3}$ (which holds whenever $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$, confining $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(\zeta_{12})$). Let $H_{= e} := \{l \in H_{\mathrm{deep}} : -v_\varpi(c_l) = e\}$. Then:
1. **(Exact Atom Partition of 3-Cells by $e_3 = -v_\varpi(c_{l_3})$):** For any third deep piece $l_3 \in H_{\mathrm{deep}} \setminus \{l_1, l_2\}$ with depth $e_3 = -v_\varpi(c_{l_3}) \ge e_{\mathrm{sh}} + 1$:
   - If $e_3 \ge e_1$: $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$ (globally empty by [[S2400]], since $|T_{\max}| \in \{1, 3\}$ is odd).
   - If $e_3 \le e_1 - 3$ ($\delta \ge 3$): $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(\zeta_{12})$, **completely disjoint** from $(A_{l_1} \cap A_{l_2}) \setminus Q_{12}(\zeta_{12})$.
   - If $e_3 = e_1 - 2$ ($\delta = 2$): $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(-\zeta_{12})$, **completely disjoint** from $Q_{12}(\zeta_{12}) \sqcup Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12})$.
   - If $e_3 = e_1 - 1$ ($\delta = 1$): $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \subseteq Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12})$, **completely disjoint** from $Q_{12}(\zeta_{12}) \sqcup Q_{12}(-\zeta_{12})$.
2. **(Exact 3-Overlap Valuation Splitting on the Three Complement Atoms of $A_{l_1}\cap A_{l_2}$):** Consequently, outside $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$, the three complementary relative phase atoms of $A_{l_1} \cap A_{l_2}$ can ONLY be covered by third deep pieces at the two exact valuation levels $H_{= e_1 - 2}$ and $H_{= e_1 - 1}$:
   $$Q_{12}(-\zeta_{12}) \setminus U_{\le T_*} \subseteq \operatorname{Ov}_4(H_{\mathrm{deep}}) \cup \bigcup_{l_3 \in H_{= e_1 - 2}} (A_{l_1} \cap A_{l_2} \cap A_{l_3}),$$
   $$\big(Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12})\big) \setminus U_{\le T_*} \subseteq \operatorname{Ov}_4(H_{\mathrm{deep}}) \cup \bigcup_{l_3 \in H_{= e_1 - 1}} (A_{l_1} \cap A_{l_2} \cap A_{l_3}).$$
   In particular, if $H_{= e_1 - 1} = \emptyset$, then the entire codimension-1 affine hyperplane $H_{12}^{\mathrm{odd}} = Q_{12}(i\zeta_{12}) \sqcup Q_{12}(-i\zeta_{12})$ of $A_{l_1} \cap A_{l_2}$ is contained in $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$.

## Description

Sharpens [[S2242]](3) by determining exactly which third deep pieces $l_3 \in H_{\mathrm{deep}}$ can cover the three complementary phase atoms $(A_{l_1}\cap A_{l_2})\setminus Q_{12}(\zeta_{12})$ via 3-cells. Because $u_1 + u_2\zeta_{12} \equiv 0 \pmod{\varpi^3}$ implies $u_1 - u_2\zeta_{12} \equiv 2u_1 \equiv \varpi^2 \pmod{\varpi^3}$ (exact valuation $2$) and $u_1 \pm i u_2\zeta_{12} \equiv u_1(1 \mp i) \pmod{\varpi^3}$ (exact valuation $1$), any 3-cell meeting $Q_{12}(-\zeta_{12})$ must have its third piece at exact depth $e_3 = e_1 - 2$, and any 3-cell meeting $Q_{12}(\pm i\zeta_{12})$ must have its third piece at exact depth $e_3 = e_1 - 1$; third pieces with $e_3 \ge e_1$ or $e_3 \le e_1 - 3$ cannot cover a single point of $(A_{l_1}\cap A_{l_2})\setminus Q_{12}(\zeta_{12})$ outside $U_{\le T_*} \cup \operatorname{Ov}_4(H_{\mathrm{deep}})$.

## Evidence

Proved in `attacks/round31-argon/06-outside-layer-3cell-protrusion.md` Section 4 (Theorem 4.1).

## History

- 2026-10-22 created in round 31 by agent 06.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N01.md`): Minor. All displays proved. "Codimension-1 hyperplane" needs $\lambda_{l_1}+\lambda_{l_2}$ non-constant on $A_{l_1}\cap A_{l_2}$; otherwise $H_{12}^{\mathrm{odd}}$ is empty or everything, and the containment still holds. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: setting and unit pair profile are S4080(0); clause 1 is proved directly in the route.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
