---
id: S3320
title: Two-Stage Branch Phase and Coefficient Locking for Type 2+1+1 Deep 4-Cells
kind: theorem
status: refuted
referees: []
priority: high
tags: [round32, unit-pivot, 4-cell, type-2plus1plus1, phase-locking, clifford-hierarchy]
uses: [S3002, S3081, S3083]
related: [S3321, S3322, S3324]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3660
statement_sha: d899428cb0e976bb
---

## Statement

Let $e_{\mathrm{sh}} \ge 0$ be an integer shift level and let $T = \{l_1, l_2, l_3, l_4\} \subset [L]$ be a high-hull Type $(2+1+1)$ deep 4-cell with valuations $e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 3$. Let $c_l = \varpi^{-e_l} u_l$ ($u_l \in R^\times$). On the pure 4-cell intersection $\Omega_T^\circ = \bigl(\bigcap_{i=1}^4 H_{l_i}\bigr) \setminus \bigl(U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})\bigr)$, every point $x \in \Omega_T^\circ \cap \Lambda_k$ lies on a unique two-stage branch $b = (b_1, b_2) \in \{1, 2\} \times \{1, \dots, r_{b_1}\}$ ($r_{b_1} \in \{0, 1, 2\}$) characterized by:

1. **Stage-1 Pair Lock (`S3002`):** $\tau_{l_2}(x) = \zeta_{b_1} \tau_{l_1}(x)$ with $\zeta_{b_1} \in \mu_4$ satisfying $c_{l_1} + \zeta_{b_1} c_{l_2} = \varpi^{-e_3} v_{b_1}$ for $v_{b_1} \in R^\times$ (if $b_1 = 1$, $v_1 \equiv -(1+i)u_{l_1} \pmod 2$; if $b_1 = 2$, $\zeta_2 = i\zeta_1$ and $v_2 = v_1 + \varpi^{e_1 - e_3}(i - 1)\zeta_1 u_{l_2}$ when $e_3 = e_1 - 1$).
2. **Stage-2 Intermediate Lock:** $\tau_{l_3}(x) = \eta_b \tau_{l_1}(x)$ with $\eta_b \in \mu_4$ satisfying the effective 3-term valuation equation
   $$
   \tilde{c}_{123}^{(b)} := c_{l_3} + \overline{\eta_b}(c_{l_1} + \zeta_{b_1} c_{l_2}) = \varpi^{-e_4} w_b, \qquad w_b \in R^\times,
   $$
   where either $w_b \equiv -(1+i)u_{l_3} \pmod 2$ (primary branch $b_2 = 1$), or $e_4 = e_3 - 1$ and $\eta_{(b_1, 2)} = i\eta_{(b_1, 1)}$ (secondary branch $b_2 = 2$, requiring $e_4 = e_3 - 1$).
3. **Stage-3 Terminal Lock (`S3083` at level $e_4$):** $\tau_{l_4}(x) = \zeta_{34} \tau_{l_3}(x) = \zeta_{34} \eta_b \tau_{l_1}(x)$ for the unique $\zeta_{34} \in \mu_4$ satisfying $\zeta_{34} u_{l_4} \equiv i w_b \pmod 2$, and the 4-term effective coefficient is locked into $\varpi^{-e_{\mathrm{sh}}} R$:
   $$
   \tilde{c}_{1234}^{(b)} := c_{l_4} + \overline{\zeta_{34}}\tilde{c}_{123}^{(b)} = c_{l_4} + \overline{\zeta_{34}}\bigl(c_{l_3} + \overline{\eta_b}(c_{l_1} + \zeta_{b_1} c_{l_2})\bigr) \in \varpi^{-e_{\mathrm{sh}}} R.
   $$
   On the realized branch slice $\Omega_{T,b}^\circ := \{x \in \Omega_T^\circ : \tau_{l_2}(x) = \zeta_{b_1} \tau_{l_1}(x),\; \tau_{l_3}(x) = \eta_b \tau_{l_1}(x),\; \tau_{l_4}(x) = \zeta_{34}\tau_{l_3}(x)\}$, the 4-cell sum collapses identically to a single rank-1 piece:
   $$
   \sum_{i=1}^4 c_{l_i}\tau_{l_i}(x) = \tilde{c}_{1234}^{(b)} \tau_{l_4}(x) \in \varpi^{-e_{\mathrm{sh}}} R.
   $$
   The total number of realized two-stage branches satisfies $B_T = \sum_{b_1} r_{b_1} \le 4$, with $B_T \le 2$ unless $e_1 - e_3 = 1$, and $B_T = 4$ possible only when $e_1 = e_2 = e_3 + 1 = e_4 + 2$.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): locks "$v_1\equiv-(1+i)u_1\pmod2$" unsatisfiable for units; $\zeta_{34}$ not unique; sign of $v_2$ exponent wrong (route Thm 1.1 is the intended, mostly correct version)

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-04-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-04-report.md: congruences carry a spurious $i$ and route (1.4), (1.10) a wrong conjugate; the count of branches survives in S3661.
