---
id: S3329
title: Depth e_sh+2 Zero-Crosstalk Elimination of High-Hull Type 2+2 and Type 4 Deep 4-Cells
kind: theorem
status: refuted
referees: []
priority: high
tags: [round32, unit-pivot, 4-cell, type-2plus2, type-4, zero-crosstalk, rank-1-elimination]
uses: [S3000, S3003, S3327, S3328, S3929, S3930, S3931]
related: [S3331, S3334]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3672
statement_sha: 6244b21d40b977c9
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\} \subset [L]$ be any high-hull ($\dim W_T = 4$) Type $(2+2)$ or Type $(4)$ deep 4-cell across all shells $e_1 = e_2 \ge e_3 = e_4 \ge e_{\mathrm{sh}} + 2$, and let $(b_1, b_2) \in \{1, 2\}^2$ be any realized coupled branch slice $\Omega_{T,(b_1,b_2)}^\circ$ with $e_{\mathrm{eff}}(b_1, b_2) \ge e_{\mathrm{sh}} + 1$. Under any global valuation-shift assignment $\{d_u\}$ with $d_u \in \varpi^{-e_{\mathrm{sh}}} R$:

1. **Deep Coupled Slices ($e_{\mathrm{eff}}(b_1, b_2) \ge e_{\mathrm{sh}} + 3$):** On each locked sub-branch where $\tau_{l_3}(x) = \eta \tau_{l_1}(x)$, the residual is the single term $D_{T,(b_1,b_2),\eta}\tau_{l_3}(x)$ with $D_{T,(b_1,b_2),\eta} \in \varpi^{-e_{\mathrm{sh}}} R$. The ambient codimension-3 subflat $A_{T,(b_1,b_2),\eta} \subset \mathbb{F}_2^n$ defined by $(\tilde{\lambda}_{l_2} - \tilde{\lambda}_{l_1}, \tilde{\lambda}_{l_4} - \tilde{\lambda}_{l_3}, \tilde{\lambda}_{l_3} - \tilde{\lambda}_{l_1}) \equiv (a_1, a_2, a_3) \pmod 2$ satisfies $A_{T,(b_1,b_2),\eta} \setminus (U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})) = \Omega_{T,(b_1,b_2),\eta}^\circ$, eliminating the slice via **one rank-1 piece** $g_{T,(b_1,b_2),\eta}(x) = D_{T,(b_1,b_2),\eta}\tau_{l_3}(x)\mathbf{1}_{A_{T,(b_1,b_2),\eta}}(x)$ of depth $\le e_{\mathrm{sh}}$ (which is $0$ whenever $(T, (b_1, b_2), \eta)$ is a forest tree edge in `S3330`).
2. **Boundary Coupled Slices ($e_{\mathrm{eff}}(b_1, b_2) \in \{e_{\mathrm{sh}} + 1, e_{\mathrm{sh}} + 2\}$):** Both intra-pair shift sums satisfy
   $$
   D_{12}^{(b_1)} := d_{l_1} + \zeta_{b_1} d_{l_2} \in \varpi^{-(e_{\mathrm{sh}}+2)} R, \qquad D_{34}^{(b_2)} := d_{l_3} + \zeta_{b_2} d_{l_4} \in \varpi^{-(e_{\mathrm{sh}}+2)} R.
   $$
   Let $A_{T,(b_1,b_2)}^{(2)} \subset \mathbb{F}_2^n$ be the ambient codimension-2 affine subflat defined by $\tilde{\lambda}_{l_2}(x) - \tilde{\lambda}_{l_1}(x) \equiv a_1 \pmod 2$ and $\tilde{\lambda}_{l_4}(x) - \tilde{\lambda}_{l_3}(x) \equiv a_2 \pmod 2$. Then $A_{T,(b_1,b_2)}^{(2)} \setminus (U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})) = \Omega_{T,(b_1,b_2)}^\circ$, and the residual on $\Omega_{T,(b_1,b_2)}^\circ$ is eliminated with zero crosstalk by **at most two rank-1 pieces** of valuation depth $\le e_{\mathrm{sh}} + 2$:
   $$
   g_{T,(b_1,b_2)}(x) := \bigl(D_{12}^{(b_1)} \tau_{l_1}(x) + D_{34}^{(b_2)} \tau_{l_3}(x)\bigr)\mathbf{1}_{A_{T,(b_1,b_2)}^{(2)}}(x).
   $$

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): codim-2 parity subflat cannot separate $\pm i$ atoms; ambient identity claimed for Type (4), route only (2+2)

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-04-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-04-report.md: codim-2 flat cannot separate atoms, Type (4) has no ambient subflat, and the boundary keeps only the depth bound.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3087 to S3929, S3930, S3931.
