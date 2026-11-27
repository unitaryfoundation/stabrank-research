---
id: S2666
aliases: [S2666]
kind: theorem
title: "Component-wise root-shift top-shell induction preserving original shells and eliminating gap >= 3 cells"
status: refereed
priority: archived
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0041, S2240, S2342, S2660, S2661, S4120]
assumes: []
concludes: []
related: [S2344, S2506, S2664, S2665, S2667]
proofs: [attacks/round31-argon/19-top-shell-valuation-induction.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N06.md]
superseded_by:
tags: [component-collapse, root-shift, top-shell, gap-three-cells, dicke-state, round31]
statement_sha: dfdff52fc9970373
---

## Statement

In the setting of [[S2664]], assume all pieces $l \in H_{\mathrm{deep}} = H_{>e_{\mathrm{sh}}}$ ($e_{\mathrm{sh}} \ge 0$) are $\varpi^3$-normalized via [[S2342]](1). Then:

1. **(Pure-Component Root Shift Dropping Directly to $\varpi^{-e_{\mathrm{sh}}} R$):**
   For each valuation level $e \ge e_{\mathrm{sh}} + 3$ and each connected component $\mathcal{K} \subseteq H_{=e}$ of the pure 2-cell graph $\Gamma_2^{\mathrm{pure}}(H_{=e})$ (where $\{l_1, l_2\}$ is an edge iff $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$), pick a root $l_*(\mathcal{K}) \in \mathcal{K}$ and set
   $$\hat{c}_l := c_l - c_{l_*(\mathcal{K})} \in \varpi^{-e_{\mathrm{sh}}} R \qquad \forall l \in \mathcal{K} \quad (\text{with } \hat{c}_{l_*(\mathcal{K})} = 0).$$
   Then every piece $l \in H_{\ge e_{\mathrm{sh}}+3}$ is shifted directly into $\varpi^{-e_{\mathrm{sh}}} R$ in a single step without polluting any lower shell $H_{=e'}$ ($e' < e$), one root piece $l_*(\mathcal{K})$ per component is annihilated ($\hat{c}_{l_*(\mathcal{K})} = 0$), and at every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$:
   $$\sum_{l \in H} c_l s_l(x) - \sum_{l \in H} \hat{c}_l s_l(x) = \sum_{e = e_{\mathrm{sh}}+3}^{E_{\max}} \sum_{\mathcal{K} \subseteq H_{=e}} c_{l_*(\mathcal{K})} \Psi_{\mathcal{K}}(x), \qquad \Psi_{\mathcal{K}}(x) := \sum_{l \in \mathcal{K}} s_l(x),$$
   where $\Psi_{\mathcal{K}}(x) = 0$ holds at every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$ and at every $x \in \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}$ where $T_{\mathrm{deep}}(x) \cap \mathcal{K} = \{l_1, l_2\}$ are the two deepest active pieces at $x$ and $T_{\mathrm{deep}}(x) \cap (H_{=e-1} \cup H_{=e-2}) = \emptyset$.
2. **(Extended Top-Shell Graph $\widehat{\Gamma}_2(H_{\max})$ Eliminating All Gap-$\delta \ge 3$ Higher Cells):**
   On $H_{\max}$ ($E_{\max} \ge e_{\mathrm{sh}} + 3$), let $\widehat{\Gamma}_2(H_{\max})$ have edge $\{l_1, l_2\}$ whenever there exists $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ with $T_{\max}(x) = \{l_1, l_2\}$ and $T_{=E_{\max}-1}(x) = T_{=E_{\max}-2}(x) = \emptyset$. On every connected component $\widehat{\mathcal{K}}$ of $\widehat{\Gamma}_2(H_{\max})$ with root $l_*(\widehat{\mathcal{K}})$, every $l \in \widehat{\mathcal{K}}$ satisfies $c_l - c_{l_*(\widehat{\mathcal{K}})} \in \varpi^{-(E_{\max}-3)} R$, and shifting $c_l \mapsto c_l - c_{l_*(\widehat{\mathcal{K}})}$ has zero error at every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$ with $|T_{\max}(x)| \le 2$ and $T_{=E_{\max}-1}(x) = T_{=E_{\max}-2}(x) = \emptyset$ (regardless of how many pieces of depth $\le E_{\max} - 3$ are active at $x$).

## Description

Proved in `attacks/round31-argon/19-top-shell-valuation-induction.md` Section 7 (Theorem 7.1). Unifies the top-shell shift $c_l \mapsto c_l - \varpi^{-e}$ of [[S2663]] with the component root-shift $c_l \mapsto c_l - c_{l_*(\mathcal{K})}$ of [[S2342]]-[[S2343]], showing that pure 2-cell components drop directly to $\varpi^{-e_{\mathrm{sh}}} R$ without polluting lower shells, while extended top-shell components $\widehat{\mathcal{K}}$ absorb all higher-multiplicity cells whose gap below $E_{\max}$ is $\delta \ge 3$.

## Evidence

- `attacks/round31-argon/19-top-shell-valuation-induction.md` §7 (Theorem 7.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 19.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N06.md`): Minor. Both clauses hold. The proof omits $\lvert T_{\mathrm{deep}}(x)\rvert\le2$ (S2240(2), S2342(2) repair it); "lower shell" must mean $e_{\mathrm{sh}}<e'<e$. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: route 19 never invokes it; the phase step is S2662 (attacks/round36-referee/referee-N06.md).
- 2026-10-30 Round 36: needs clause 1 and Branch A of S2662, which stand; re-pointed to S4120, and uses trimmed per N06; attacks/round36-referee/Z5-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
