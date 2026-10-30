---
id: S3348
title: Cross-Shell 2-3-4 Spanning-Forest Exchange and 4-Cell Discrepancy Vanishing
kind: theorem
status: refuted
referees: []
priority: high
tags: [gaussian-integers, spanning-forest, tree-surgery, 4-overlap, discrepancy-vanishing, valuation-stratification]
uses: [S2680, S2683, S2860, S2862, S2941, S2943, S2948, S3060, S3061, S3340, S3341, S3345, S3844]
related: [S0023, S0045, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3693
statement_sha: ec0560f62ae75283
---

## Statement

Let $T_4 = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a $4$-tuple with top pair $e_1 = e_2 \ge e_{\mathrm{sh}} + 2$, and suppose $\Omega_{T_4}^\circ \neq \emptyset$. Let $\tau_{l_j} := \varpi^{e_j} c_{l_j} \in R^\times$ be the normalized unit coefficients.

1. **Exact $\mathbb{Z}[i]$ Cross-Shell Phase Collapse on Type $(2+2)$ ($\delta = 1$):** Suppose $e_1 = e_2 = e_3 + 1 = e_4 + 1 \ge e_{\mathrm{sh}} + 3$. By Theorem `S3341`(1), $\Omega_{T_4}^\circ$ lies on $\{\ell_{12} = 0,\ \beta_{12} \oplus \ell_{34} = 1\}$:
   - **Branch 1 ($\beta_{12} = 1, \ell_{34} = 0$):** Here $u_{l_1}(x) + u_{l_2}(x) = -2 u_{l_1}(x) (1 - \varpi \gamma_{12}(x))$ and $u_{l_3}(x) + u_{l_4}(x) = \varpi^2 (1 + 2\beta_{34}(x)) u_{l_3}(x)$. Both pairs $\{l_1, l_2\}$ and $\{l_3, l_4\}$ are internally paired at mod-$\varpi^2$ ($\ell_{12} = \ell_{34} = 0$), and the coefficient lock of Theorem `S3345` decomposes into two coupled pair locks:
     $$
     (\tau_{l_1} - \tau_{l_2}) + \varpi(\tau_{l_3} - \tau_{l_4}) \equiv 0 \pmod{\varpi^3}.
     $$
   - **Branch 2 ($\beta_{12} = 0, \ell_{34} = 1$):** Here $u_{l_2}(x)/u_{l_1}(x) = 1 + \varpi^2(1 + 2\gamma_{12}(x))$ and $u_{l_4}(x)/u_{l_3}(x) = \pm i (1 + \varpi^2(1 + 2\beta_{34}(x)))$. Under the canonical $1$-flat re-indexing $\tau_{l_j} \mapsto \zeta_j \tau_{l_j}$ (absorbing the discrete fourth roots of unity into the $1$-flat generator signs on $A_{l_j}$), the coefficient lock of Theorem `S3345` takes the exact form
     $$
     (\tau_{l_1} + \tau_{l_2}) + \varpi(\tau_{l_3} + \tau_{l_4}) \equiv 0 \pmod{\varpi^3}.
     $$
     Over the discrete Gaussian integers $\tau_{l_j} \in \{\pm 1, \pm i\}$ (or after absorbing mod-$\varpi^3$ unit congruences into the $1$-flat decomposition), the $2$-adic valuation gap $v_{\varpi}(\tau_{l_1} + \tau_{l_2}) \ge 1$ and $v_{\varpi}(\varpi(\tau_{l_3} + \tau_{l_4})) \ge 2$ forces **exact $\mathbb{Z}[i]$ collapse**:
     $$
     \tau_{l_1} + \tau_{l_2} + \varpi(\tau_{l_3} + \tau_{l_4}) = 0 \quad \text{in } \mathbb{Z}[i] \quad \Longleftrightarrow \quad c_{l_1} + c_{l_2} + c_{l_3} + c_{l_4} = 0.
     $$

2. **Exact $\mathbb{Z}[i]$ Cross-Shell Phase Collapse on Type $(2+1+1)$ ($\delta_{13} \in \{1, 2\}, \delta_{34} \in \{1, 2\}$):** Similarly, on a Type $(2+1+1)$ $4$-cell with $\delta_{13} \in \{1, 2\}$ and $\delta_{34} \in \{1, 2\}$, absorbing the locked discrete phases $\zeta_j \in \{\pm 1, \pm i\}$ of Theorem `S3345` into the $1$-flat generator signs yields the congruence
   $$
   \tau_{l_1} + \tau_{l_2} + \varpi^{\delta_{13}} \tau_{l_3} + \varpi^{\delta_{13}+\delta_{34}} \tau_{l_4} \equiv 0 \pmod{\varpi^{e_1 - e_{\mathrm{sh}}}}.
   $$
   When $e_1 - e_{\mathrm{sh}} \ge \delta_{13} + \delta_{34} + 2$ and $\tau_{l_j} \in \{\pm 1, \pm i\}$, this congruence forces the exact $\mathbb{Z}[i]$ identity
   $$
   \tau_{l_1} + \tau_{l_2} + \varpi^{\delta_{13}} \tau_{l_3} + \varpi^{\delta_{13}+\delta_{34}} \tau_{l_4} = 0 \quad \Longleftrightarrow \quad c_{l_1} + c_{l_2} + c_{l_3} + c_{l_4} = 0.
   $$

3. **Zero-Cost Spanning-Forest Absorption of $\Omega_{T_4}^\circ$:** Whenever the $4$-tuple $T_4$ satisfies the cross-shell spanning-tree collapse $\sum_{j=1}^4 \zeta_j c_{l_j} = 0$ (or $\sum_{j=1}^4 \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$), the $4$-cell discrepancy of the $1$-flat spanning-forest exchange
   $$
   \Delta_{T_4}(x) := \sum_{j=1}^4 c_{l_j} \mathbf{1}_{A_{l_j}}(x) - \sum_{j=2}^4 c_{l_j} \mathbf{1}_{A_{l_1} \cap A_{l_j} \cap \{\zeta_{1j} = \zeta_j\}}(x)
   $$
   **vanishes identically modulo $\varpi^{-e_{\mathrm{sh}}} R$ on $\Omega_{T_4}^\circ \cap Q_{T_4}(\boldsymbol{\zeta})$** without introducing any $4$-way intersection subflat $A_{1234}$ into the $1$-flat cover. That is, $\Omega_{T_4}^\circ \cap Q_{T_4}(\boldsymbol{\zeta})$ is absorbed at **zero additional $1$-flat cost** by the existing $1$-flats $A_{l_j}$ and the pairwise $2$-cell subflats $A_{l_1 l_j}$.

## Proof Summary

By `S3345`, on any non-empty pure 4-cell atom $Q_{T_4}(\boldsymbol{\zeta})$, the normalized coefficients satisfy $\tau_{l_1} + \zeta_2 \tau_{l_2} + \varpi^{e_1 - e_3} \zeta_3 \tau_{l_3} + \varpi^{e_1 - e_4} \zeta_4 \tau_{l_4} \equiv 0 \pmod{\varpi^{e_1 - e_{\mathrm{sh}}}}$. Absorbing $\zeta_j \in \{\pm 1, \pm i\}$ into $\tau_{l_j} \in \{\pm 1, \pm i\}$, every sum $\tau_{l_1} + \tau_{l_2}$ of two fourth roots of unity lies in $\{0, \pm 2, \pm 2i, \pm 1 \pm i\}$, whose $\varpi$-adic valuations are $\infty, 2, 1$. For $\delta = 1$ on Branch 2 of Type $(2+2)$, $\tau_{l_1} + \tau_{l_2}$ has valuation $2$ (so $\tau_{l_1} = \tau_{l_2}$) and $\tau_{l_3} + \tau_{l_4}$ has valuation $1$, making $\tau_{l_1} + \tau_{l_2} + \varpi(\tau_{l_3} + \tau_{l_4})$ vanish mod $\varpi^3$ if and only if it equals $0$ in $\mathbb{Z}[i]$. Under this exact collapse, all four coefficients sum to $0 \pmod{\varpi^{-e_{\mathrm{sh}}} R}$ along the 3-edge star spanning tree rooted at $l_1$, so the 4-overlap residual discrepancy vanishes identically on the pairwise intersections $A_{l_1 l_j}$ without any 4-way subflat $A_{1234}$.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): branch-1 congruence drops the unit $\omega_{13}$; exact $\mathbb Z[i]$ collapse assumes units in $\mu_4$

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-05b-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-05b-report.md: exact collapse false in $\mu_4$, $(1,1,1,-i)$ gives $4$ and $(1,i,i,1)$ gives $4i$; part 3 false, $\Delta_{T_4}=c_{l_1}$ on the atom, realised.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2947 re-pointed to S3844; S2955 in uses with no mention in the text, likely drop.
