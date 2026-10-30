---
id: S3324
title: Exact 4-Term Unit-Pivot Shift Identity for Type 2+1+1 Deep 4-Cells
kind: theorem
status: refuted
referees: []
priority: high
tags: [round32, unit-pivot, 4-cell, type-2plus1plus1, shift-identity]
uses: [S3085, S3320, S3323]
related: [S3325, S3330]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3662
statement_sha: 6de4278e37a4a697
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\}$ be a Type $(2+1+1)$ deep 4-cell ($e_1 = e_2 > e_3 \ge e_{\mathrm{sh}} + 2$, $e_3 > e_4 \ge e_{\mathrm{sh}} + 1$). Let $\{d_u\}_{u \in H_{\mathrm{deep}}}$ be arbitrary valuation-shifted coefficients ($d_u \in \varpi^{-e_{\mathrm{sh}}} R$). On any realized two-stage branch slice $\Omega_{T,b}^\circ$ ($b = (b_1, b_2)$) where $\tau_{l_2}(x) = \zeta_{b_1}\tau_{l_1}(x)$, $\tau_{l_3}(x) = \eta_b \tau_{l_1}(x)$, and $\tau_{l_4}(x) = \zeta_{34}\tau_{l_3}(x)$ with $\zeta_{b_1}, \eta_b, \zeta_{34} \in \mu_4$, the residual shift sum
$$
\Delta_{T,b}(x) := d_{l_1}\tau_{l_1}(x) + d_{l_2}\tau_{l_2}(x) + d_{l_3}\tau_{l_3}(x) + d_{l_4}\tau_{l_4}(x)
$$
collapses identically to the single-term expression
$$
\Delta_{T,b}(x) = \Bigl(d_{l_4} + \overline{\zeta_{34}}\bigl(d_{l_3} + \overline{\eta_b}(d_{l_1} + \zeta_{b_1} d_{l_2})\bigr)\Bigr)\tau_{l_4}(x).
$$
Because $\zeta_{b_1}, \eta_b, \zeta_{34} \in \mu_4 \subset R^\times$ are exact units in $R = \mathbb{Z}[i]$, the linear recurrence $\Delta_{T,b}(x) \equiv 0$ can be solved for **any one** of the four variables $(d_{l_1}, d_{l_2}, d_{l_3}, d_{l_4})$ in terms of the other three over $\varpi^{-e_{\mathrm{sh}}} R$ with **zero valuation loss**:

- **Downward Terminal Pivot (solving for $d_{l_4} \in H_{=e_4}$):**
  $$
  d_{l_4} = -\overline{\zeta_{34}}\bigl(d_{l_3} + \overline{\eta_b}(d_{l_1} + \zeta_{b_1} d_{l_2})\bigr) = \tilde{c}_{1234}^{(b)} \in \varpi^{-e_{\mathrm{sh}}} R \qquad (\text{under } d_{l_i} = c_{l_i},\; i=1,2,3).
  $$
- **Downward Intermediate Pivot (solving for $d_{l_3} \in H_{=e_3}$):**
  $$
  d_{l_3} = -\zeta_{34} d_{l_4} - \overline{\eta_b}(d_{l_1} + \zeta_{b_1} d_{l_2}) \in \varpi^{-e_{\mathrm{sh}}} R.
  $$
- **Horizontal Top-Pair Pivot (solving for $d_{l_2} \in H_{=e_1}$):**
  $$
  d_{l_2} = -\overline{\zeta_{b_1}}\bigl(d_{l_1} + \eta_b(d_{l_3} + \zeta_{34} d_{l_4})\bigr) \in \varpi^{-e_{\mathrm{sh}}} R.
  $$

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): "$d_4=\dots=\tilde c_{1234}$" false (off by $c_4$); range $e_4\ge e_{\mathrm{sh}}+1$ where the lock needs $+3$

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-04-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-04-report.md: $d_{l_4}=\tilde{c}_{1234}$ is off by $c_{l_4}$ and range $+1$ needs $+3$; S3662 fixes the range and the pivot claim.
