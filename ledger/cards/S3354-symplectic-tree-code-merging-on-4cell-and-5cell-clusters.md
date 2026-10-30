---
id: S3354
title: Symplectic Tree-Code Merging on 4-Cell and 5-Cell Clusters
kind: theorem
status: stated
referees: []
priority: normal
tags: [gaussian-integers, symplectic-geometry, tree-code-merging, lagrangian-foliation, 4-overlap, 5-overlap]
uses: [S2680, S2683, S2860, S2941, S2942, S3064, S3065, S3066, S3340, S3341, S3342, S3348, S3351]
related: [S0023, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: d0c69c829f535627
---

## Statement

Fix a top-shell leader pair $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ ($e_1 = e_2 \ge e_{\mathrm{sh}} + 2$) with symplectic rank $2r_{12}$ on $L_{12} = \{\ell_{12} = 0\} \subseteq A_{12}$ (and on $\widetilde{L}_{12} = \{\ell_{12} = 1\}$). Choose a fixed maximal isotropic (Lagrangian) foliation of $L_{12}$ (and $\widetilde{L}_{12}$) into $2^{r_{12}}$ parallel isotropic flats $\{F_\alpha\}_{\alpha \in \mathbb{F}_2^{r_{12}}}$ of codimension $r_{12}$ in $L_{12}$, so that on each leaf $F_\alpha$ the quadratic character $\beta_{12}|_{F_\alpha}(x) = \langle w_\alpha, x \rangle \oplus c_\alpha$ is an exact $\mathbb{F}_2$-affine functional. Let $\mathcal{C}_{12}^{(4,5)}$ be the cluster of all pure $4$-cells $\Omega_{T_4}^\circ$ and pure $5$-cells $\Omega_{T_5}^\circ$ sharing the top leader pair $\{l_1, l_2\}$ with $m_1(T) \in \{0, 1, 2\}$. Then:

1. **Universal Affine Linearization on Every Leaf $F_\alpha$:** For every $T \in \mathcal{C}_{12}^{(4,5)}$ and every leaf $F_\alpha$, the restriction of the universal quadratic lock of Theorem `S3342` to $F_\alpha \cap A_T$ is an **exact $\mathbb{F}_2$-affine hyperplane** inside $F_\alpha \cap A_T$:
   $$
   \langle w_\alpha, x \rangle \oplus c_\alpha \oplus \bigoplus_{j \ge 3:\, e_j = e_1 - 1} \ell_{1j}(x) = (1 \oplus m_1(T) \oplus m_2(T)) \bmod 2.
   $$

2. **Simultaneous Tree-Code Merging Across All Sibling $4$-Cells and $5$-Cells:** Suppose a sub-cluster of sibling tuples $\mathcal{S} \subseteq \mathcal{C}_{12}^{(4,5)}$ shares the same pairwise intersection spaces on $F_\alpha$ and satisfies the cross-shell spanning-forest locks of Theorem `S3348`/`S3351`. Then on each leaf $F_\alpha$, all tuples $T \in \mathcal{S}$ are simultaneously resolved by the **same leaf-restricted pairwise $1$-flats** $F_\alpha \cap B_{l_1 l_j}(\zeta_j)$, with **zero multiplicative blow-up** across the $|\mathcal{S}|$ sibling cells: the total $1$-flat cost of the entire cluster $\mathcal{C}_{12}^{(4,5)}$ on $A_{12} \setminus \mathrm{Ov}_6(H_{\mathrm{deep}})$ is bounded by $O(2^{r_{12}})$ leaf subflats (at most $2$ affine subflats per leaf $F_\alpha$ for the top pair, plus the leaf-sliced pairwise subflats), independent of the number of deep indices $M = |H_{\mathrm{deep}}|$ when the pairwise directions coalesce!

## Proof Summary

Because $\omega_{12}|_{F_\alpha} \equiv 0$ on each leaf $F_\alpha$ of the Lagrangian foliation, $\beta_{12}|_{F_\alpha}(x) = \langle w_\alpha, x \rangle \oplus c_\alpha$ is affine-linear on $F_\alpha$. Substituting this into the universal $m$-cell equation of `S3342` makes the active slice of every $T \in \mathcal{C}_{12}^{(4,5)}$ on $F_\alpha \cap A_T$ an exact affine hyperplane. Applying the ambient pairwise pruning of `S3351` inside each leaf $F_\alpha$ absorbs all locked $4$-cells and $5$-cells in $\mathcal{S}$ along the leaf-sliced pairwise flats $F_\alpha \cap B_{l_1 l_j}(\zeta_j)$ without introducing separate $4$-way or $5$-way flats per tuple.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): verdict Overclaimed: part 2 vague, rests on S3351; route cites S2883, S3023, S2882, S2524, S0425, none in uses
