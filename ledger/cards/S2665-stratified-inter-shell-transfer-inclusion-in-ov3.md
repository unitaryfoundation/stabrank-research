---
id: S2665
aliases: [S2665]
kind: theorem
title: "Stratified inter-shell transfer inclusion E_{e_sh+2} subseteq Ov_3(H_deep) \\ U_<=T* and shell decomposition"
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S2342, S2664]
assumes: []
concludes: []
related: [S2343, S2344, S2403, S2666, S2669]
proofs: [attacks/round31-argon/19-top-shell-valuation-induction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N06.md]
superseded_by:
tags: [valuation-induction, inter-shell-transfer, 3-overlap, 4-overlap, dicke-state, round31]
statement_sha: 7c991dff22172b37
---

## Statement

In the setting of [[S2664]], fix any integer $e_{\mathrm{sh}} \ge 0$, let $H_{\mathrm{deep}} = H_{>e_{\mathrm{sh}}} = \{l \in H : -v_\varpi(c_l) \ge e_{\mathrm{sh}} + 1\}$, and run the top-shell coefficient shift downward from $e = E_{\max}$ to $e = e_{\mathrm{sh}} + 3$ (when $E_{\max} \ge e_{\mathrm{sh}} + 3$), obtaining coefficients $\tilde{c}_l := c_l^{(e_{\mathrm{sh}}+2)} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ for all $l \in H$. Then:

1. **(Pairwise Disjointness of Effective Adjacent Shells Inside $H_{\mathrm{deep}}$):**
   For every step $e \in [e_{\mathrm{sh}}+3, E_{\max}]$, since $-v_\varpi(c_l^{(e)}) \le -v_\varpi(c_l)$ for all $l \in H$, the three step-$e$ shells $H_{=e}^{\mathrm{eff}}$, $H_{=e-1}^{\mathrm{eff}}$, and $H_{=e-2}^{\mathrm{eff}}$ are pairwise disjoint subsets of $H_{\ge e-2} \subseteq H_{\mathrm{deep}}$.
2. **(Inclusion of Step-$e$ and Cumulative Defect Loci in Stratified Triples and 4-Overlaps):**
   For every $e \in [e_{\mathrm{sh}}+3, E_{\max}]$, the step-$e$ defect locus $\mathcal{N}_e^{\mathrm{eff}}$ satisfies
   $$\mathcal{N}_e^{\mathrm{eff}} \subseteq \Big(\operatorname{Ov}_4\big(H_{=e}^{\mathrm{eff}}\big) \cup \big(\operatorname{Ov}_2(H_{=e}^{\mathrm{eff}}) \cap \operatorname{Ov}_1(H_{=e-1}^{\mathrm{eff}} \sqcup H_{=e-2}^{\mathrm{eff}})\big)\Big) \setminus U_{\le T_*} \subseteq \big(\operatorname{Ov}_2(H_{\ge e}) \cap \operatorname{Ov}_3(H_{\ge e-2})\big) \setminus U_{\le T_*}.$$
   Consequently, the cumulative defect locus $\mathcal{E}_{e_{\mathrm{sh}}+2} := \bigcup_{e=e_{\mathrm{sh}}+3}^{E_{\max}} \mathcal{N}_e^{\mathrm{eff}}$ satisfies
   $$\mathcal{E}_{e_{\mathrm{sh}}+2} \subseteq \bigcup_{e=e_{\mathrm{sh}}+3}^{E_{\max}} \Big(\operatorname{Ov}_4\big(H_{=e}^{\mathrm{eff}}\big) \cup \big(\operatorname{Ov}_2(H_{=e}^{\mathrm{eff}}) \cap \operatorname{Ov}_1(H_{=e-1}^{\mathrm{eff}} \sqcup H_{=e-2}^{\mathrm{eff}})\big)\Big) \setminus U_{\le T_*} \subseteq \big(\operatorname{Ov}_2(H_{\ge e_{\mathrm{sh}}+3}) \cap \operatorname{Ov}_3(H_{\mathrm{deep}})\big) \setminus U_{\le T_*},$$
   and at every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \mathcal{E}_{e_{\mathrm{sh}}+2})$, $\sum_{l \in H} \tilde{c}_l s_l(x) = \mathbf{1}_{\Lambda_k}(x)$ with $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$.

## Description

Proved in `attacks/round31-argon/19-top-shell-valuation-induction.md` Section 6 (Theorem 6.1). Stopping the downward top-shell induction at $e = e_{\mathrm{sh}} + 3$ leaves all high coefficients in $\varpi^{-(e_{\mathrm{sh}}+2)} R$ without ever shifting shells $e_{\mathrm{sh}}+1$ or $e_{\mathrm{sh}}+2$. Because at every step $e \ge e_{\mathrm{sh}} + 3$ the three shells $e, e-1, e-2$ lie inside $H_{\ge e_{\mathrm{sh}}+1} = H_{\mathrm{deep}}$ and are pairwise disjoint, every point of $\mathcal{E}_{e_{\mathrm{sh}}+2}$ must lie either in an equi-shell 4-overlap $\operatorname{Ov}_4(H_{=e}^{\mathrm{eff}})$ or in an adjacent-shell $(2+1)$ transfer triple $\operatorname{Ov}_2(H_{=e}^{\mathrm{eff}}) \cap \operatorname{Ov}_1(H_{=e-1}^{\mathrm{eff}} \sqcup H_{=e-2}^{\mathrm{eff}}) \subseteq \operatorname{Ov}_3(H_{\mathrm{deep}})$.

## Evidence

- `attacks/round31-argon/19-top-shell-valuation-induction.md` §6 (Theorem 6.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 19.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N06.md`): Correct. Depth never increases, so the shells are disjoint inside $H_{\ge e-2}$; the inclusions follow from S2664(3) for $e\ge e_{\mathrm{sh}}+3$. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: route 19 never invokes it (attacks/round36-referee/referee-N06.md).
- 2026-10-30 Round 36: S2662 reached only through S2664, so the edge is dropped; uses trimmed per N06; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
