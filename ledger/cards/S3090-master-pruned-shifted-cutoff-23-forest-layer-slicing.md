---
id: S3090
title: "Master Pruned Shifted-Cutoff 2-3 Forest Layer-Slicing Theorem"
kind: theorem
status: refuted
priority: high
tags: [dicke-state, stabilizer-rank, shifted-cutoff, layer-slicing, 2-3-forest, pruned-defect-locus]
uses: [S0001, S0041, S0164, S2142, S2260, S2401, S2402, S2403, S2643, S2644, S2669, S2670, S2671, S2681, S2682, S2683, S3082, S3083, S3084, S3085, S3086, S3087, S3088, S3089, S3921, S3922, S3750, S3923]
related: [S0023, S0351, S0622, S2149]
proofs: [attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md]
created: 2026-10-22
history:
  - {date: 2026-10-22, author: round31-argon-40, summary: "Prove the master pruned shifted-cutoff 2-3 forest layer-slicing theorem combining S2643, S2669-S2671, S2802, and the 4-branch 3-cell locking and collapse theory."}
superseded_by: S3931
statement_sha: 36ff15e4a4c1026e
---

## Statement

Let $n \ge k \ge 2$, fix an integer cutoff $e_{\mathrm{cut}} \ge 0$ such that $\deg_{\mathbb{F}_2}(P_{T, e_{\mathrm{cut}}+2}) \le k - 1$ (in particular $e_{\mathrm{cut}} = 0$ for $k \in \{3, 5\}$, or $e_{\mathrm{cut}} = 2$ for $k = 7$), and let $\ket{D_k^n} = \sum_{l \in L} c_l\tau_l(x)\ket{x}$ be an exact Pauli-frame-aligned stabilizer decomposition over $R = \mathbb{Z}[1/2, i]$.

After applying the 2-Cell Component Collapse (`S2643`), Downward 2–3 Forest Shift Propagation (`S3085`), Horizontal Leader-Component Fusion (`S3086`), Rank-1 Zero-Crosstalk High-Hull 3-Cell Elimination (`S3087`), and 4-Cell Component Pruning (`S3089`), the naive defect locus $\mathcal{E}_{e_{\mathrm{cut}}+2}$ is replaced by the **pruned residual defect locus**
$$\mathcal{E}_{e_{\mathrm{cut}}+2}^{\mathrm{pruned}} := \mathcal{E}_{e_{\mathrm{cut}}+2}^{(2,\mathrm{res})} \;\cup\; \mathcal{E}_{e_{\mathrm{cut}}+2}^{(3,\mathrm{res})} \;\cup\; \mathcal{E}_{e_{\mathrm{cut}}+2}^{(4,\mathrm{res})} \;\cup\; \mathcal{E}_{e_{\mathrm{cut}}+2}^{(\ge 5)},$$
where:
1. **$\mathcal{E}_{e_{\mathrm{cut}}+2}^{(2,\mathrm{res})}$ (Boundary Shell-$e_{\mathrm{cut}}+2$ 2-Cells):** Pure 2-cell cores $\Omega_{\{l_1, l_2\}}^\circ$ at the single boundary shell $e_{\mathrm{diff}}(l_1, l_2) = e_{\mathrm{cut}} + 2$ (all pure 2-cells with $e_{\mathrm{diff}} \ge e_{\mathrm{cut}} + 3$ and all weight-pure atoms $Q_{12}(+1), Q_{12}(\pm i)$ are completely eliminated with zero auxiliary flats).
2. **$\mathcal{E}_{e_{\mathrm{cut}}+2}^{(3,\mathrm{res})}$ (Boundary and Cycle-Obstructed Low-Hull 3-Cells):**
   - Boundary 3-cells with $e_3 \in \{e_{\mathrm{cut}} + 1, e_{\mathrm{cut}} + 2\}$ and hull dimension $\dim F_*(T) \le T_*(e_{\mathrm{cut}})$, and
   - Cycle-obstructed deep 3-cell branch slices ($e_3 \ge e_{\mathrm{cut}} + 3$, not absorbed by the maximal triangular 2–3 forest $\mathcal{H}_{2,3}$) of low hull dimension $\dim F_*(T, b) \le T_*(e_{\mathrm{cut}})$,
   whereas **all** tree-pivoted/fused 3-cell branch slices ($e_3 \ge e_{\mathrm{cut}} + 3$) are eliminated with **zero auxiliary flats**, and **all** residual high-hull 3-cells ($\dim F_*(T, b) > T_*(e_{\mathrm{cut}})$) are eliminated with **zero crosstalk** via single rank-1 pieces (`S3087`).
3. **$\mathcal{E}_{e_{\mathrm{cut}}+2}^{(4,\mathrm{res})}$ (Residual Uncollapsed 4-Cells):** Uncollapsed $\delta = 1$ resonant or coupled Type $(2+2)$ 4-cells, residual Type $(2+1+1)$ 4-cells with $e_{\mathrm{diff}}(l_1, l_2) = e_3$ (or $e_1 - e_3 = 1$), and non-component-paired Type $(4)$ 4-cells (`S3089`).
4. **$\mathcal{E}_{e_{\mathrm{cut}}+2}^{(\ge 5)}$:** Residual overlap cells of multiplicity $\ge 5$ in $\mathcal{E}_{e_{\mathrm{cut}}+2} \cap \operatorname{Ov}_{\ge 5}$.

Consequently, covering $\mathcal{E}_{e_{\mathrm{cut}}+2}^{\mathrm{pruned}}$ by affine flats $\mathcal{H}_{\mathrm{pruned}}$ and indexing the eliminated high-hull 3-cell flats by $\mathcal{T}_{3,\mathrm{high}}$ yields the master pruned layer-slicing bound
$$\binom{n}{k} \le |L| \cdot D_k\big(T_*(e_{\mathrm{cut}})\big) + \sum_{F \in \mathcal{T}_{3,\mathrm{high}}} D_k(\dim F) + h_{\mathcal{E}_{e_{\mathrm{cut}}+2}^{\mathrm{pruned}}}(k),$$
where $h_{\mathcal{E}_{e_{\mathrm{cut}}+2}^{\mathrm{pruned}}}(k) := \sum_{H \in \mathcal{H}_{\mathrm{pruned}}} D_k(\dim H) \le h_{\mathcal{E}_{e_{\mathrm{cut}}+2}}(k)$.

## Proof Sketch

Combine Theorem `S3080` with the zero-discrepancy shift propagation across the maximal triangular 2–3 hypergraph $\mathcal{H}_{2,3}$ (`S2643`, `S3085`, `S3086`), the rank-1 zero-crosstalk elimination of residual high-hull 3-cells (`S3087`), the single-atom confinement of $\delta = 1$ 3-cells (`S3088`), and the 4-cell pruning theorem (`S3089`). Every cell collapsed with $\Delta \equiv 0$ and $\tilde{c}_l \in R$ satisfies the truncated polynomial identity modulo $\varpi^{e_{\mathrm{cut}}+2} R$ without adding any affine-flat indicator to $\mathcal{H}_{\mathrm{pruned}}$.

## Verification

Full proof in `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md` (Theorem S3090).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R15.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R15.md`): Wrong. With the card's hull $T_*$ and $L$ all pieces, CE-A gives $\binom nk\le\binom nk-1$. Route 11.1 is a different theorem (threshold $T_*$, low $L$); the sealed 4-cell list also rests on S3089's false pr
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
- 2026-10-30 attacks/round35-repair/W2-H-report.md: Wrong by CE-A; S3931 has a dimension cutoff, any admissible shift, and a 4-overlap term keeping points on corrected hulls.
