---
id: S2121
aliases: [S2121]
kind: theorem
title: "Private-cell rigidity for 0/1 targets"
status: proved
priority: normal
date: 2026-10-14
round: attacks/round30-structure
uses: [S0663, S1040, S1901]
assumes: []
concludes: []
related: [S2120, S2122, S2124]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: []
superseded_by:
tags: [zero-one-target, private-cell, clifford-phase, reed-muller, valuation-pinning]
---

## Statement

Let $t = \sum_{l=1}^M b_l s_l \in V \cap \{0,1\}^{2^n}$ be a $0/1$-valued target with $b_l \in K^\times$ ($s_l = \tau_l \mathbf{1}_{A_l}$, $\tau_l : A_l \to \mu_4$). Suppose piece $l$ has a non-empty private cell $C_{\{l\}} = A_l \setminus \bigcup_{m \ne l} A_m \ne \emptyset$. Then:

1. **(Constant target and unit coefficient):** $t|_{C_{\{l\}}} \equiv 1$ on all of $C_{\{l\}}$, $b_l \in \mu_4 = \{\pm 1, \pm i\}$ (hence $v_\varpi(b_l) = 0$), and $\tau_l|_{C_{\{l\}}} \equiv b_l^{-1}$. After absorbing $b_l \in \mu_4$ into $s_l$, $b_l = 1$ and $s_l|_{C_{\{l\}}} \equiv 1$.
2. **(Phase rigidity on the private affine span):** Writing $s_l(x) = i^{\eta_l + 2\lambda_l(x) + 2 q_l(x)} \mathbf{1}_{A_l}(x)$ in local coordinates on $A_l \cong \mathbb{F}_2^d$ with $\lambda_l$ affine $\mathbb{F}_2$-linear and $q_l$ quadratic $\mathbb{F}_2$-valued, the parity phase $\mathrm{Im}(i^{2\lambda_l(x)}) = 0$ is identically zero on $C_{\{l\}}$. Consequently $\lambda_l$ is constant on the affine hull $\mathrm{aff}_{\mathbb{F}_2}(C_{\{l\}}) \subseteq A_l$, so $s_l|_{\mathrm{aff}(C_{\{l\}})}$ is real-valued ($\{\pm 1\}$-valued) and $(-1)^{q_l}|_{C_{\{l\}}} \equiv 1$.
3. **(Density threshold for full constancy on $A_l$):** If $|C_{\{l\}}| > \frac{1}{2}|A_l|$, then $\mathrm{aff}(C_{\{l\}}) = A_l$, so $s_l$ is real-valued on all of $A_l$. If $|C_{\{l\}}| > \frac{3}{4}|A_l|$, then $q_l \equiv 0$ on $A_l$ (by the minimum distance $2^{d-2}$ of $\mathrm{RM}(2, d)$), so $b_l s_l = \mathbf{1}_{A_l}$ is a flat indicator on all of $A_l$.

## Notes

Theorem 1.2 of `attacks/round30-structure/23-cell-01-rank.md`. Gives the $k=1$ base case of the cell classification for $0/1$ targets: any piece with a private point has depth $0$ ($v_\varpi(b_l) = 0$) and trivial phase on its private cell.
