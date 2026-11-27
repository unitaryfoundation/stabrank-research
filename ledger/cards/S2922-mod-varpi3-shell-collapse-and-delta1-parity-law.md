---
id: S2922
aliases: [S2922]
kind: lemma
title: Universal mod-varpi-cubed shell coefficient collapse and delta-1 3-cell parity-hyperplane confinement
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S2240, S2342, S2400]
assumes: []
concludes: []
related: [S2149, S2346, S2404, S4080]
proofs: [attacks/round31-argon/32-computational-wave2-dicke-ov3.md#sec-2]
referees: [attacks/round35-repair/referee-R07.md]
superseded_by:
tags: [padic-valuation, shell-collapse, 3-cell, parity-hyperplane, round31-wave2]
statement_sha: 525db93cf2274dea
---

## Statement

Let $t = \sum_{l=1}^M c_l \phi_l = \mathbf{1}_{\Lambda_k}$ on $\mathbb{F}_2^n$ with $\phi_l(x) = \mathbf{1}_{A_l}(x)\tau_l(x)$ and $\tau_l(x) = i^{q_l(x)}$ ($q_l : \mathbb{F}_2^n \to \mathbb{Z}_4$), and assume every deep piece $l \in H_{\mathrm{deep}}$ is normalized per [[S2342]](1) so that $\varpi^{e_l} c_l \equiv 1 \pmod{\varpi^3}$, i.e., $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ with $r_l \in R = \mathbb{Z}_{(2)}[i]$. Then:
1. **(Pointwise $\pmod{\varpi^3}$ Shell Collapse):** For every $l \in H_{\mathrm{deep}}$, the modified coefficient $\tilde{c}_l := c_l - \varpi^{-e_l} = \varpi^{-(e_l - 3)} r_l$ satisfies $v_\varpi(\tilde{c}_l) \ge -(e_l - 3) = v_\varpi(c_l) + 3$ (dropping the valuation depth of every piece by at least $3$), and for any valuation shell $H_{=e} = \{l \in H_{\mathrm{deep}} : -v_\varpi(c_l) = e\}$, at every point $x \in \mathbb{F}_2^n$ where $T_{=e}(x) := \{l \in H_{=e} : x \in A_l\}$ satisfies $\sum_{l \in T_{=e}(x)} \tau_l(x) = 0$, we have the exact identity
   $$\sum_{l \in H_{=e}} \tilde{c}_l \phi_l(x) = \sum_{l \in H_{=e}} c_l \phi_l(x).$$
2. **(Parity-Hyperplane Confinement Law on $\delta = 1$ 3-Cells):** Let $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ have $2+1$ valuation profile $e_1 = e_2 = e > e_3 = e - \delta \ge e_{\mathrm{sh}} + 1$ with $e \ge e_{\mathrm{sh}} + 3$, and let $\ell_{12}(x) := (q_2(x) - q_1(x)) \bmod 2 \in \mathbb{F}_2$. At every $x \in C_T^{\mathrm{deep}} \setminus U_{\le T_*}$:
   - If $\delta = 1$, then $(q_2(x) - q_1(x)) \bmod 4 \in \{1, 3\}$ ($\bar{\tau}_{l_1}(x)\tau_{l_2}(x) \in \{\pm i\}$), so $\ell_{12}(x) = (q_2(x) - q_1(x)) \bmod 2 = 1$ identically.
   - If $\delta = 2$ and $e_3 \ge e_{\mathrm{sh}} + 2$, then $(q_2(x) - q_1(x)) \bmod 4 = 0$ ($\bar{\tau}_{l_1}(x)\tau_{l_2}(x) = +1$, $\ell_{12}(x) = 0$).
   - If $\delta \ge 3$, then $(q_2(x) - q_1(x)) \bmod 4 = 2$ ($\bar{\tau}_{l_1}(x)\tau_{l_2}(x) = -1$, $\ell_{12}(x) = 0$).

## Description

Establishes two direct consequences of the $\mu_4 \xrightarrow{\sim} (R/\varpi^3 R)^\times$ phase normalization ([[S2342]]) used by Agents 18, 19, and 20: (1) subtracting the leading $\varpi^{-e_l}$ term from every normalized coefficient $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ simultaneously drops the $\varpi$-adic depth of every piece by $\ge 3$ while leaving the shell sum unchanged at every point where the leading phases cancel ($\sum_{l \in T_{=e}(x)} \tau_l(x) = 0$), without needing any spanning-tree path decomposition; and (2) under $\mu_4$-normalization ($\zeta_{12} = -1$), every gap-$\delta = 1$ 3-cell is confined to the odd-parity affine hyperplane $\ell_{12}(x) = (q_2(x) - q_1(x)) \bmod 2 = 1$, whereas $\delta = 2$ and $\delta \ge 3$ 3-cells lie in the even-parity hyperplane $\ell_{12}(x) = 0$.

## Evidence

Proved in `attacks/round31-argon/32-computational-wave2-dicke-ov3.md` (Section 2.1, Lemma 2.1) and verified in `scripts/round31_wave2_dicke_ov3.py` (Experiment 2).

## History

- 2026-10-22 created and proved in round 31 wave 2 by Agent 32.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R07.md`): Correct. Both clauses proved from S2240(1) and the normalization. Proof never invokes S2602; remove it from `uses`. |
- 2026-10-30 attacks/round35-repair/W2-C-report.md: S2602 entry dropped; route 32 never cites S2602, the proof is S2240(1) and the normalization (R07).
- 2026-10-30 attacks/round36-referee/Z1-report.md: both clauses follow from S2240(1) and the normalization (R07); S2401 only names $\zeta_{12}$.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
