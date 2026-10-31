---
id: S2121
aliases: [S2121]
kind: theorem
title: "Private-cell rigidity for 0/1 targets"
status: refuted
priority: normal
date: 2026-10-14
round: attacks/round30-structure
uses: [S0001, S0100, S2100]
assumes: []
concludes: []
related: [S2120, S2122, S2124, S0663, S1040, S1901, S4251]
proofs: [attacks/round30-structure/23-cell-01-rank.md]
referees: [attacks/round30-structure/27-referee23-poset-01-depth.md]
superseded_by: S4251
tags: [zero-one-target, private-cell, clifford-phase, reed-muller, valuation-pinning]
statement_sha: b64ab89d74f555eb
---

## Statement

Let $t = \sum_{l=1}^M b_l s_l \in V \cap \{0,1\}^{2^n}$ be a $0/1$-valued target with $b_l \in K^\times$ ($s_l = \tau_l \mathbf{1}_{A_l}$, $\tau_l : A_l \to \mu_4$). Suppose piece $l$ has a non-empty private cell $C_{\{l\}} = A_l \setminus \bigcup_{m \ne l} A_m \ne \emptyset$. Then:

1. **(Constant target and unit coefficient):** $t|_{C_{\{l\}}} \equiv 1$ on all of $C_{\{l\}}$, $b_l \in \mu_4 = \{\pm 1, \pm i\}$ (hence $v_\varpi(b_l) = 0$), and $\tau_l|_{C_{\{l\}}} \equiv b_l^{-1}$. After absorbing $b_l \in \mu_4$ into $s_l$, $b_l = 1$ and $s_l|_{C_{\{l\}}} \equiv 1$.
2. **(Phase rigidity on the private affine span):** Writing $s_l(x) = i^{\eta_l + 2\lambda_l(x) + 2 q_l(x)} \mathbf{1}_{A_l}(x)$ in local coordinates on $A_l \cong \mathbb{F}_2^d$ with $\lambda_l$ affine $\mathbb{F}_2$-linear and $q_l$ quadratic $\mathbb{F}_2$-valued, the parity phase $\mathrm{Im}(i^{2\lambda_l(x)}) = 0$ is identically zero on $C_{\{l\}}$. Consequently $\lambda_l$ is constant on the affine hull $\mathrm{aff}_{\mathbb{F}_2}(C_{\{l\}}) \subseteq A_l$, so $s_l|_{\mathrm{aff}(C_{\{l\}})}$ is real-valued ($\{\pm 1\}$-valued) and $(-1)^{q_l}|_{C_{\{l\}}} \equiv 1$.
3. **(Density threshold for full constancy on $A_l$):** If $|C_{\{l\}}| > \frac{1}{2}|A_l|$, then $\mathrm{aff}(C_{\{l\}}) = A_l$, so $s_l$ is real-valued on all of $A_l$. If $|C_{\{l\}}| > \frac{3}{4}|A_l|$, then $q_l \equiv 0$ on $A_l$ (by the minimum distance $2^{d-2}$ of $\mathrm{RM}(2, d)$), so $b_l s_l = \mathbf{1}_{A_l}$ is a flat indicator on all of $A_l$.

## Notes

Theorem 1.2 of `attacks/round30-structure/23-cell-01-rank.md`. Gives the $k=1$ base case of the cell classification for $0/1$ targets: any piece with a private point has depth $0$ ($v_\varpi(b_l) = 0$) and trivial phase on its private cell.

**Referee Note (`27-referee23-poset-01-depth.md`):** In item 2 of the Statement, the local phase parameterization means $\tau_l(x) = \kappa_l i^{\lambda_l(x)}(-1)^{q_l(x)}$, so squaring $\tau_l(x) = 1$ on $C_{\{l\}}$ gives $(-1)^{\lambda_l(x)} = \kappa_l^{-2}$ constant on $C_{\{l\}}$, hence $\lambda_l$ is constant on $\mathrm{aff}_{\mathbb{F}_2}(C_{\{l\}})$.

## Evidence

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N64.md`, under this card.

## History

- 2026-10-14 refereed Correct by round 30 route 27 (attacks/round30-structure/27-referee23-poset-01-depth.md Section 1.2.2): unit pinning b_l in mu_4, affine hull constancy of lambda_l, and Reed-Muller >3/4 density threshold verified. Status set to refereed.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N64.md`): Wrong. Item 2's form $i^{\eta+2\lambda+2q}$ is not the route's $\kappa i^\lambda(-1)^q$. Counterexample: $s_1=(-1)^{x_1+x_1x_2}$, $\lambda=x_1$, $q=x_1x_2$; both item 2 conclusions fail. Items 1 and 3 stand. |
- 2026-10-31 Referee N64: item 2's exponent form is not the route's and both conclusions fail. Successor S4251 keeps items 1, 3 and restates item 2. attacks/round36-referee/Y9-report.md.
