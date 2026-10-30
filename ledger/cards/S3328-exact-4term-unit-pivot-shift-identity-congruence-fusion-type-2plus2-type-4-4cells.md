---
id: S3328
title: Exact 4-Term Unit-Pivot Shift Identity and Congruence-Class Fusion for Type 2+2 and Type 4 4-Cells
kind: theorem
status: refuted
referees: []
priority: high
tags: [round32, unit-pivot, 4-cell, type-2plus2, type-4, shift-identity, congruence-fusion]
uses: [S3085, S3324, S3327, S3928, S3664, S3667]
related: [S3329, S3330]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3668
statement_sha: f69dbfe19ee2d24b
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\}$ be a Type $(2+2)$ or Type $(4)$ deep 4-cell ($e_1 = e_2 \ge e_3 = e_4 \ge e_{\mathrm{sh}} + 3$). Assign shallow-congruence class variables $d_{\mathcal{C}} \in \varpi^{-e_{\mathrm{sh}}} R$ to each equivalence class $\mathcal{C} \in \mathrm{Cl}_{\mathrm{sh}}(H_{=e})$ (`S3089`), so that $d_{l'} = \overline{\xi_{l,l'}} d_l + (c_{l'} - \overline{\xi_{l,l'}} c_l)$ whenever $l' \sim_{\mathrm{sh}} l$ with $c_{l'} - \overline{\xi_{l,l'}} c_l \in \varpi^{-e_{\mathrm{sh}}} R$.

1. **Automatic Vanishing of Doubly Coherent Slices Under Arbitrary Class Shifts:** On any doubly coherent slice $\Omega_{T,(1,1)}^\circ$ where $e_{\mathrm{eff}}(1,1) \le e_{\mathrm{sh}}$, we have $l_1 \sim_{\mathrm{sh}} l_2$ (with $\overline{\xi_{l_1,l_2}} = -\overline{\zeta_1}$) and $l_3 \sim_{\mathrm{sh}} l_4$ (with $\overline{\xi_{l_3,l_4}} = -\overline{\zeta_1'}$). For **any** choice of class variables $d_{\mathcal{C}(l_1)}, d_{\mathcal{C}(l_3)} \in \varpi^{-e_{\mathrm{sh}}} R$, the intra-pair shift sums are invariant:
   $$
   d_{l_1} + \zeta_1 d_{l_2} = c_{l_1} + \zeta_1 c_{l_2} \in \varpi^{-e_{\mathrm{sh}}} R, \qquad d_{l_3} + \zeta_1' d_{l_4} = c_{l_3} + \zeta_1' c_{l_4} \in \varpi^{-e_{\mathrm{sh}}} R,
   $$
   so the subtracted shift sum satisfies $\Delta_{T,(1,1)}(x) = \bigl((d_{l_1} - c_{l_1}) + \zeta_1(d_{l_2} - c_{l_2})\bigr)\tau_{l_1}(x) + \bigl((d_{l_3} - c_{l_3}) + \zeta_1'(d_{l_4} - c_{l_4})\bigr)\tau_{l_3}(x) \equiv 0$ identically on $\Omega_{T,(1,1)}^\circ$, with **zero constraint** on $d_{\mathcal{C}(l_1)}$ or $d_{\mathcal{C}(l_3)}$.
2. **Exact 4-Term Unit-Pivot Identity on Deep Coupled Slices ($e_{\mathrm{eff}}(b_1, b_2) \ge e_{\mathrm{sh}} + 3$):** On any deep coupled slice where $\tau_{l_3}(x) = \eta_{b_1,b_2} \tau_{l_1}(x)$, the residual shift sum collapses to the single-term expression
   $$
   \Delta_{T,(b_1,b_2)}(x) = \Bigl(d_{l_3} + \zeta_{b_2} d_{l_4} + \overline{\eta_{b_1,b_2}}(d_{l_1} + \zeta_{b_1} d_{l_2})\Bigr)\tau_{l_3}(x).
   $$
   Because $\zeta_{b_1}, \zeta_{b_2}, \eta_{b_1,b_2} \in \mu_4 \subset R^\times$:
   - If $l_3 \not\sim_{\mathrm{sh}} l_4$ (which always holds when $b_2 = 1$ since $e_{34}(1) = e_{\mathrm{eff}} \ge e_{\mathrm{sh}} + 3$), then $\mathcal{C}(l_3) \ne \mathcal{C}(l_4)$ are distinct classes in $H_{=e_3}$, and solving $\Delta_{T,(b_1,b_2)} \equiv 0$ for $d_{l_4}$ (or $d_{l_3}$) gives the exact unit pivot
     $$
     d_{l_4} = -\overline{\zeta_{b_2}}\bigl(d_{l_3} + \overline{\eta_{b_1,b_2}}(d_{l_1} + \zeta_{b_1} d_{l_2})\bigr) \in \varpi^{-e_{\mathrm{sh}}} R.
     $$
   - If $l_3 \sim_{\mathrm{sh}} l_4$ (possible only when $b_2 = 2$ and $e_{34}(1) \le e_{\mathrm{sh}}$ while $e_{34}(2) = e_3 - 1 = e_{\mathrm{eff}}$), then on Type $(2+2)$ we have $b_1 = 1$ (`S3327(1)`), so $e_{12}(1) = e_{\mathrm{eff}} \ge e_{\mathrm{sh}} + 3$, whence $\mathcal{C}(l_1) \ne \mathcal{C}(l_2)$ are **always distinct** classes in $H_{=e_1}$, and solving $\Delta_{T,(1,2)} \equiv 0$ horizontally for $d_{l_2}$ in $H_{=e_1}$ gives the exact unit pivot
     $$
     d_{l_2} = -\overline{\zeta_1}\bigl(d_{l_1} + \eta_{1,2}(d_{l_3} + \zeta_2 d_{l_4})\bigr) \in \varpi^{-e_{\mathrm{sh}}} R.
     $$

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): 2b fails for $\zeta=+1$ (route restricts to $\zeta=-1$)

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-04-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-04-report.md: clause 2b fails at $\zeta=+1$, since $l_1\equiv_{\mathrm{sh}}l_2$ is compatible with a coupled branch.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3089 to S3928, S3664, S3667.
