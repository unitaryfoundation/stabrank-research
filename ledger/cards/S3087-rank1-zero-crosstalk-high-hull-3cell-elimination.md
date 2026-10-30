---
id: S3087
title: "Universal Rank-One Zero-Crosstalk Elimination of Residual High-Hull 3-Cells"
kind: theorem
status: deprecated
priority: high
tags: [dicke-state, stabilizer-rank, 3-cells, zero-crosstalk, high-hull-elimination, rank-one-replacement]
uses: [S0001, S0041, S0164, S2401, S2402, S2643, S2681, S2682, S2683, S3085, S3086, S3921, S3922, S3750, S3923]
related: [S0023, S0351, S0622]
proofs: [attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md]
created: 2026-10-22
history:
  - {date: 2026-10-22, author: round31-argon-40, summary: "Upgrade S2802 to eliminate residual cycle-obstructed high-hull 3-cells across all shells e_3 >= e_cut + 1, collapsing them into a single rank-1 stabilizer piece of depth <= e_cut whenever e_3 >= e_cut + 3."}
superseded_by: S3931
statement_sha: ab1438407a19349d
---

## Statement

Fix an integer cutoff $e_{\mathrm{cut}} \ge 0$ and let $T = \{l_1, l_2, l_3\} \subset L$ be any residual cycle-obstructed 3-cell in $\mathcal{E}_{e_{\mathrm{cut}}+2} \cap \operatorname{Ov}_3$ (not already absorbed by downward 2–3 forest shift propagation `S3085` or horizontal leader-component fusion `S3086`) with ordered depths $e_1 = e_2 \ge e_3 \ge e_{\mathrm{cut}} + 1$ whose branch slice $\Omega_{T, b}^\circ = F_*(T, b)$ is a high-dimensional flat ($\dim_{\mathbb{F}_2} F_*(T, b) > T_*(e_{\mathrm{cut}})$). Then:

1. **Deep Residual 3-Cells ($e_3 \ge e_{\mathrm{cut}} + 3$): Exact Single Rank-1 Piece Replacement at Depth $\le e_{\mathrm{cut}}$:** On $\Omega_{T, b}^\circ = F_*(T, b)$, the unshifted 3-piece sum collapses via Theorem `S3081`(4) into a **single** rank-1 stabilizer piece supported on $F_*(T, b)$:
   $$\sum_{j=1}^3 c_{l_j}\tau_{l_j}(x)\,\mathbf{1}_{F_*(T, b)}(x) = \tilde{c}_{l_3}^{(b)}(l_1, l_2)\,\tau_{l_3}(x)\,\mathbf{1}_{F_*(T, b)}(x)$$
   whose coefficient $\tilde{c}_{l_3}^{(b)}(l_1, l_2) \in \varpi^{-e_{\mathrm{cut}}} R$ already has **shifted valuation at least $0$** ($\varpi^{e_{\mathrm{cut}}} \tilde{c}_{l_3}^{(b)}(l_1, l_2) \in R$). Furthermore, under the component shift $\Delta_{T, b}(x) = \sum_{j=1}^3 d_{l_j}\tau_{l_j}(x)$ induced by the already-fixed shifts $d_{l_j}$ of $l_1, l_2, l_3$, the shifted sum on $F_*(T, b)$ equals
   $$\sum_{j=1}^3 c'_{l_j}\tau_{l_j}(x)\,\mathbf{1}_{F_*(T, b)}(x) = c'_{T, b}\,\tau_{l_3}(x)\,\mathbf{1}_{F_*(T, b)}(x), \qquad c'_{T, b} := \overline{\eta_b}\big(c'_{l_1} + \zeta_b c'_{l_2}\big) + c'_{l_3} \in \varpi^{-e_{\mathrm{cut}}} R,$$
   so subtracting the single compensating stabilizer piece $-\Delta_{T, b}(x)\mathbf{1}_{F_*(T, b)}(x) = -(\overline{\eta_b}(d_{l_1} + \zeta_b d_{l_2}) + d_{l_3})\tau_{l_3}(x)\mathbf{1}_{F_*(T, b)}(x)$ restores the exact depth-$\le e_{\mathrm{cut}}$ single piece $\tilde{c}_{l_3}^{(b)}(l_1, l_2)\tau_{l_3}(x)\mathbf{1}_{F_*(T, b)}(x)$ on $F_*(T, b)$ with **zero crosstalk** against $L \setminus T$ (since $F_*(T, b) \cap A_l = \varnothing$ for all $l \notin T$).
2. **Boundary Residual 3-Cells ($e_3 \in \{e_{\mathrm{cut}} + 1, e_{\mathrm{cut}} + 2\}$): Zero-Crosstalk Elimination (`S2802`):** For any residual high-hull 3-cell with $e_3 \in \{e_{\mathrm{cut}} + 1, e_{\mathrm{cut}} + 2\}$ (or $e_1 > e_2 > e_3 \ge e_{\mathrm{cut}} + 1$), the high-dimensional flat $F_*(T)$ is disjoint from $\bigcup_{l \notin T} A_l$, so adding at most 3 compensating pieces supported on $F_*(T)$ eliminates $F_*(T)$ from $\mathcal{E}_{e_{\mathrm{cut}}+2}$ with **zero new crosstalk** and adds at most $D_k(\dim F_*(T))$ to the layer-slicing bound (since $\mathbf{1}_{F_*(T)}$ is a single affine-flat indicator on $F_*(T)$).

## Proof Sketch

Because $F_*(T, b) \subset \Omega_T^\circ = (A_{l_1} \cap A_{l_2} \cap A_{l_3}) \setminus \bigcup_{l \notin T} A_l$, every piece $l \notin T$ vanishes identically on $F_*(T, b)$ (`S2802`). When $e_3 \ge e_{\mathrm{cut}} + 3$, Theorem `S3081`(1) and (4) lock $\tau_{l_1}(x) = \overline{\eta_b}\tau_{l_3}(x)$ and $\tau_{l_2}(x) = \zeta_b\overline{\eta_b}\tau_{l_3}(x)$ across all of $F_*(T, b)$, collapsing any linear combination $\sum_{j=1}^3 \alpha_j \tau_{l_j}(x)\mathbf{1}_{F_*(T, b)}(x)$ into the **single** rank-1 stabilizer piece $(\overline{\eta_b}(\alpha_1 + \zeta_b \alpha_2) + \alpha_3)\tau_{l_3}(x)\mathbf{1}_{F_*(T, b)}(x)$ of depth $\le e_{\mathrm{cut}}$. When $e_3 \in \{e_{\mathrm{cut}}+1, e_{\mathrm{cut}}+2\}$, `S2802` eliminates $F_*(T)$ with zero crosstalk against $L \setminus T$, and in the polynomial layer-slicing method (`S3080`) a single flat indicator $\mathbf{1}_{F_*(T)}$ of cost $D_k(\dim F_*(T))$ absorbs the entire polynomial discrepancy on $F_*(T)$.

## Verification

Full proof in `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md` (Theorem S3087).

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R15.md`): Overclaimed. Clause 1 holds when the slice is a flat. Clause 2's disjointness of $F_*(T)$ from every other $A_l$ means $\Omega_T^\circ$ is a flat; S2802 and route 8.1(2) give disjointness only outside $\mathrm{Ov}
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
- 2026-10-30 attacks/round35-repair/W2-H-report.md: Overclaimed; sealed flat hypothesis and disjointness not proved; S3929, S3930, S3931 hold the rank-one formula, parity separation and zero-cost correction in corrected form.
