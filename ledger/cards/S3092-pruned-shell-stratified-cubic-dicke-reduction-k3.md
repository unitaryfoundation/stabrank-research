---
id: S3092
title: "Pruned Shell-Stratified Cubic Dicke Reduction at k = 3"
kind: proposition
status: refuted
priority: high
tags: [dicke-state, stabilizer-rank, k3, cubic-dicke-reduction, shell-stratified-slicing, component-collapse]
uses: [S0001, S0041, S0164, S2260, S2643, S2669, S2671, S3085, S3086, S3087, S3089, S3090, S3921, S3922, S3750, S3923]
related: [S0023, S0351, S0622]
proofs: [attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md]
created: 2026-10-22
history:
  - {date: 2026-10-22, author: round31-argon-40, summary: "Specialize the pruned 2-3 forest layer-slicing reduction to k = 3, sharpening S2671."}
superseded_by: S3933
statement_sha: beb0c234e8ea44ed
---

## Statement

Let $n \ge 3$ and $k = 3$, and set $e_{\mathrm{cut}} = 0$ with quadratic growth function
$$D_3(d) = 1 + d + \binom{d}{2}.$$
For any exact Pauli-frame-aligned stabilizer decomposition $\ket{D_3^n} = \sum_{l \in L} c_l\tau_l(x)\ket{x}$ over $R = \mathbb{Z}[1/2, i]$:

1. **Shell-1 Stratified Cubic Bound (Pruned `S2671`):** Under the shell-1 stratification (`S2671`) combined with 2–3 Forest Component Collapse (`S3085`, `S3086`), Rank-1 High-Hull 3-Cell Elimination (`S3087`), and 4-Cell Pruning (`S3089`), the residual defect locus $\mathcal{E}_1^{\mathrm{pruned}}$ (or $\mathcal{E}_2^{\mathrm{pruned}}$ on subspaces where the shell-1 degree-4 carry term vanishes on $A_l$) satisfies
   $$\binom{n}{3} \le |L| \cdot D_3(T_*) + \sum_{F \in \mathcal{T}_{3,\mathrm{high}}} D_3(\dim F) + h_{\mathcal{E}^{\mathrm{pruned}}}(3),$$
   where all pure 2-cells with $e_{\mathrm{diff}} \ge 3$, all tree-pivoted and horizontally fused 3-cell branch slices with $e_3 \ge 3$, all high-hull 3-cells (moved to $\mathcal{T}_{3,\mathrm{high}}$ with zero crosstalk), and all component-linked Type $(2+2)$, Type $(2+1+1)$ ($\delta_{13} \ge 2, e_{\mathrm{diff}}(l_1, l_2) \ne e_3$), and Type $(4)$ 4-cells are pruned from $\mathcal{E}^{\mathrm{pruned}}$.
2. **Conditional Superlinear Target at $k = 3$:** Whenever $T_* = o(n)$ and $\sum_{F \in \mathcal{T}_{3,\mathrm{high}}} D_3(\dim F) + h_{\mathcal{E}^{\mathrm{pruned}}}(3) \le (1 - \Omega(1))\binom{n}{3}$,
   $$|L| \ge \frac{\Omega(n^3)}{D_3(T_*)} = \omega(n).$$

## Proof Sketch

Combine the cubic shell-stratified layer slicing theorem (`S2671`) with the 2–3 forest shift propagation and defect pruning of Theorem `S3090` at $k = 3$. Because every collapsed cell has identically zero shift discrepancy $\Delta \equiv 0$ and shifted coefficients in $R$, all collapsed 2-cells ($e_{\mathrm{diff}} \ge 3$), 3-cells ($e_3 \ge 3$), and component-linked 4-cells are removed from the defect cover cost $h_{\mathcal{E}^{\mathrm{pruned}}}(3)$.

## Verification

Full proof in `attacks/round31-argon/40-shifted-cutoff-iterated-shell-slicing-k5.md` (Corollary S3092).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R15.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R15.md`): Wrong. CE-A at $k=3$ refutes clause 1. Also $\mathcal E_1^{\mathrm{pruned}}$ is undefined, S2671 is the $k=5$ card, and carry degree 4 exceeds $k-1=2$. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: slicing or elimination form, S2802 edge to be re-pointed to S3879 or S3878.
- 2026-10-30 attacks/round35-repair/W2-H-report.md: Wrong by CE-A at $k=3$; S3931 has no degree hypothesis, so S3933 is an instance.
