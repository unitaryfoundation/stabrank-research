---
id: S2640
aliases: [S2640]
kind: theorem
title: "Universal shell-wide varpi-cubed canonical reference subtraction and tree-free iterated 3-step valuation descent off Ov_3(H_deep)"
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2240, S2242, S2342]
assumes: []
concludes: []
related: [S2344, S2346, S2400, S2401, S2641, S2643, S2343]
proofs: [attacks/round31-argon/18-iterated-component-collapse-3cells.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N05.md]
tags: [phase-normalization, valuation-shell, component-collapse, valuation-descent, H-deep, round31]
statement_sha: 09fc203eae2db30b
---

## Statement

Let $(R, \varpi)$ be the local DVR $\mathbb{Z}_{(2)}[i]$ at $\varpi = 1+i$ ($\varpi^2 = 2i$, $v_\varpi(2) = 2$), and let $t_{\mathrm{deep}}(x) = \sum_{l \in H_{\mathrm{deep}}} c_l s_l(x)$ ($s_l = \tau_l \mathbf{1}_{A_l}$) be the deep high piece of a stabilizer decomposition of $\mathbf{1}_{\Lambda_k}$ with dimension threshold $T_* \ge k$ and shallow cutoff $e_{\mathrm{sh}} \ge 0$, where $H_{\mathrm{deep}} = \{l \in H : e_l := -v_\varpi(c_l) \ge e_{\mathrm{sh}} + 1\}$. Assume every $l \in H_{\mathrm{deep}}$ is $\varpi^3$-normalized via [[S2342]](1) so that $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ with $r_l \in R$, and for each valuation shell $H_{=e} := \{l \in H_{\mathrm{deep}} : -v_\varpi(c_l) = e\}$ define the unweighted shell sum $\Sigma_e(x) := \sum_{l \in H_{=e}} s_l(x)$.

1. **(Universal Shell-Wide Coefficient Alignment Without Edges):** Every pair of pieces $l_1, l_2 \in H_{=e}$ in the same valuation shell $H_{=e}$ automatically satisfies $c_{l_1} - c_{l_2} = \varpi^{-(e-3)}(r_{l_1} - r_{l_2}) \in \varpi^{-(e-3)} R$ without requiring any 2-cell edge or spanning tree. Subtracting the universal shell constant $\varpi^{-e_l}$ from each $l \in H_{\ge e_{\mathrm{sh}}+3}$,
   $$\tilde{c}_l^{(1)} := \begin{cases} c_l - \varpi^{-e_l} = \varpi^{-(e_l - 3)} r_l & \text{if } e_l \ge e_{\mathrm{sh}} + 3, \\ c_l & \text{if } e_{\mathrm{sh}} + 1 \le e_l \le e_{\mathrm{sh}} + 2, \end{cases}$$
   drops the $\varpi$-adic depth of every piece in $H_{\ge e_{\mathrm{sh}}+3}$ by at least $3$ ($-v_\varpi(\tilde{c}_l^{(1)}) \le e_l - 3$) and satisfies for all $x \in \mathbb{F}_2^n$:
   $$\sum_{l \in H_{\mathrm{deep}}} c_l s_l(x) = \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l^{(1)} s_l(x) + \sum_{e \ge e_{\mathrm{sh}} + 3} \varpi^{-e} \Sigma_e(x).$$

2. **(Identical Vanishing of All Shell Sums Off $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$):** For every $e \ge e_{\mathrm{sh}} + 3$ and every $x \in \mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$, $\Sigma_e(x) = 0$. Consequently, $\sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l^{(1)} s_l(x) = t_{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ holds pointwise on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$.

3. **(Tree-Free Iterated 3-Step Valuation Descent):** Iterating the canonical $\varpi^3$-phase normalization and shell-constant subtraction of Part 1 for $R_{\mathrm{iter}} := \max(0, \lceil (\max_{l \in H_{\mathrm{deep}}} e_l - e_{\mathrm{sh}} - 2)/3 \rceil)$ steps produces coefficients $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ on the original pieces $\{s_l\}_{l \in H_{\mathrm{deep}}}$ such that $\sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l s_l(x) = t_{\mathrm{deep}}(x)$ on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$, recovering [[S2343]] canonically without constructing $G_2$ or choosing spanning trees.

## Description

Reveals that under the canonical $\varpi^3$-phase normalization $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ of [[S2342]](1), all pieces in a valuation shell $H_{=e}$ already share the exact same leading 3-jet $\varpi^{-e} \pmod{\varpi^{-(e-3)} R}$ without needing a connected component or spanning tree in $G_2$. Subtracting $\varpi^{-e_l}$ drops every piece's depth by at least $3$ in one step while shifting the sum by $\sum_{e \ge e_{\mathrm{sh}}+3} \varpi^{-e} \Sigma_e(x)$, which vanishes identically off $U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}})$.

## Evidence

Proved in `attacks/round31-argon/18-iterated-component-collapse-3cells.md`, Section 1 (Theorem 1.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 18.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N05.md`): Correct. Algebra of clause 1 and pointwise shell vanishing are right; the iteration survives because each cited congruence is used pointwise on $X_2$ only. |
- 2026-10-30 attacks/round36-referee/Z4-report.md: S0065, S2142, S2241 never invoked; S2343 is only compared with (attacks/round36-referee/referee-N05.md).
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
