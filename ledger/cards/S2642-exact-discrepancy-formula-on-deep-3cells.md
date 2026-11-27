---
id: S2642
aliases: [S2642]
kind: theorem
title: "Exact discrepancy formula on deep 3-cells under 2-cell-preserving coefficient replacements"
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2242, S2342, S4080]
assumes: []
concludes: []
related: [S2402, S2403, S2643]
proofs: [attacks/round31-argon/18-iterated-component-collapse-3cells.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N05.md]
tags: [deep-3-cell, discrepancy-formula, component-collapse, valuation-obstruction, round31]
statement_sha: dc89f72b2df0cd9e
---

## Statement

In the setting of [[S2641]], let $(\tilde{c}_l)_{l \in H_{\mathrm{deep}}} \in (\varpi^{-(e_{\mathrm{sh}}+2)} R)^{H_{\mathrm{deep}}}$ be any coefficient vector on the original high pieces $\{s_l\}_{l \in H_{\mathrm{deep}}}$ that agrees with $t_{\mathrm{deep}}(x)$ on $\mathbb{F}_2^n \setminus (U_{\le T_*} \cup \operatorname{Ov}_3(H_{\mathrm{deep}}))$, and put $d_l := c_l - \tilde{c}_l$.

1. **(2-Cell Component Locking of Shifts $d_l$):** On every connected component $\mathcal{K}$ of the active 2-cell graph $G_2 = (H_{\mathrm{deep}}, E_2)$ of depth $e_{\mathcal{K}} \ge e_{\mathrm{sh}} + 3$, every pair $l_1, l_2 \in \mathcal{K}$ satisfies $d_{l_1} = d_{l_2}$ (and $d_{l_1} - d_{l_2} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ for any replacement matching $t_{\mathrm{deep}}$ modulo $\varpi^{-(e_{\mathrm{sh}}+2)} R$), with $v_\varpi(d_l) = -e_{\mathcal{K}}$.

2. **(Exact 3-Cell Discrepancy Formula):** On any non-empty deep 3-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ ($T = \{l_1, l_2, l_3\}$, $e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 1$, $\delta = e_1 - e_3 \ge 1$), the discrepancy $\Delta_T(x) := t_{\mathrm{deep}}(x) - \sum_{j=1}^3 \tilde{c}_{l_j}\tau_{l_j}(x) = \sum_{j=1}^3 d_{l_j}\tau_{l_j}(x)$ satisfies:
   $$\Delta_T(x) = \begin{cases} (d_{l_1} - d_{l_2})\tau_{l_1}(x) + d_{l_3}\tau_{l_3}(x) & \text{if } \delta \ge 3, \\ (d_{l_1} + d_{l_2})\tau_{l_1}(x) + d_{l_3}\tau_{l_3}(x) & \text{if } \delta = 2, \\ \bigl(d_{l_1} + s(x)i d_{l_2}\bigr)\tau_{l_1}(x) + d_{l_3}\tau_{l_3}(x) & \text{if } \delta = 1\ (s(x) \in \{\pm 1\}). \end{cases}$$
   In particular, when $\delta \ge 3$ and $d_{l_1} = d_{l_2}$, the leader-pair discrepancy vanishes identically and $\Delta_T(x) = d_{l_3}\tau_{l_3}(x)$, which vanishes identically if $d_{l_3} = 0$ ($e_3 \le e_{\mathrm{sh}} + 2$ with $\tilde{c}_{l_3} = c_{l_3}$) and has exact valuation $-e_3$ whenever $e_3 \ge e_{\mathrm{sh}} + 3$.

## Description

Gives the exact formula for the residual discrepancy $\Delta_T(x) = t_{\mathrm{deep}}(x) - \sum_{j=1}^3 \tilde{c}_{l_j}\tau_{l_j}(x)$ on any deep 3-cell under a 2-cell-preserving coefficient replacement. Shows that for $\delta \ge 3$ with $d_{l_1} = d_{l_2}$, the discrepancy comes purely from the third piece $d_{l_3}\tau_{l_3}(x)$ and therefore vanishes identically whenever $l_3$ lies in the unshifted shell $d_{l_3} = 0$.

## Evidence

Proved in `attacks/round31-argon/18-iterated-component-collapse-3cells.md`, Section 3 (Theorem 3.1).

## History

- 2026-10-22 created in round 31 wave 2 by agent 18.
- 2026-10-30 attacks/round35-repair/W2-L-report.md: "setting of S2641" is the normalization; phases come from S2401, already in `uses`.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N05.md`): Minor. Formulas hold; $\delta=2$ at $e_3=e_{\rm sh}+1$ is not given by S2401(3), but one congruence mod $\varpi^3$ repairs it. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: phases are S4080(1)-(4a). Gap 2 at $e_3=e_{sh}+1$ needs S4080(3), which states it (attacks/round36-referee/referee-N05.md).
- 2026-10-30 attacks/round36-referee/Z4-report.md: listed, never invoked (attacks/round36-referee/referee-N05.md). The Z1 line handles S2401.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it.
