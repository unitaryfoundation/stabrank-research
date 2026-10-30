---
id: S3001
slug: phase-atom-two-term-collapse-all-shells
title: Universal 2-term phase-atom collapse and parity locking of deep 3-cells across all shells delta >= 1
kind: theorem
status: refuted
priority: high
tags: [dicke, fixed-k, 3-overlap, phase-atom, two-term-collapse, parity-locking, round31]
uses: [S0001, S0047, S0100, S2240, S2242, S2341, S2342, S2343, S2401, S2403, S2643, S2644, S2681, S2682, S2801, S2880, S3000]
related: [S0023, S0045, S0351, S0622, S2803, S2804, S2805]
proofs: [attacks/round31-argon/36-leader-pair-absorption-k3-k5.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3872
statement_sha: 7745232a91cd4e52
---

## Statement

Let $\{l_1, l_2\} \in \binom{H_{\mathrm{deep}}}{2}$ be an equal-valuation leader pair ($e_1 = e_2 \ge e_{\mathrm{sh}} + 2$, $u_2 \equiv -u_1\bar{\zeta}_{12} \pmod{\varpi^2}$, $A_{12} = A_{l_1} \cap A_{l_2} \ne \emptyset$). For each phase atom $Q_{12}(\zeta) = \{x \in A_{12} : \bar{\tau}_{l_1}(x)\tau_{l_2}(x) = \zeta\}$ ($\zeta \in \mu_4$), define $\hat{c}_{12}(\zeta) := c_{l_1} + \zeta c_{l_2}$ and $e_{12}(\zeta) := -v_\varpi(\hat{c}_{12}(\zeta))$. Then:
1. **(Universal 2-Term Collapse and Unique Relative-Parity Locking):** On every phase atom $Q_{12}(\zeta)$, $c_{l_1}\tau_{l_1}(x) + c_{l_2}\tau_{l_2}(x) = \hat{c}_{12}(\zeta)\tau_{l_1}(x)$ holds identically, with $e_{12}(\pm i\zeta_{12}) = e_1 - 1$ ($\delta = 1$), $e_{12}(-\zeta_{12}) = e_1 - 2$ ($\delta = 2$), and $e_{12}(\zeta_{12}) = e_{\mathrm{diff}}(l_1, l_2) \le e_1 - 3$ ($\delta \ge 3$). Consequently, for every $l_3 \in \mathcal{T}_3(l_1, l_2)$ and $\zeta \in \mu_4$ with $\Omega_{\{l_1,l_2,l_3\}}^\circ(\zeta) := \Omega_{\{l_1,l_2,l_3\}}^\circ \cap Q_{12}(\zeta) \ne \emptyset$:
   - $\hat{c}_{12}(\zeta)\tau_{l_1}(x) + c_{l_3}\tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ on $\Omega_{\{l_1,l_2,l_3\}}^\circ(\zeta)$ with $e_3 = e_{12}(\zeta)$;
   - the relative parity $\lambda_{l_1}(x) - \lambda_{l_3}(x) \equiv a_{13}(\zeta) \pmod 2$ is **uniquely locked** to a single constant $a_{13}(\zeta) \in \{0, 1\}$ on $\Omega_{\{l_1,l_2,l_3\}}^\circ(\zeta)$ (so for $\delta \ge 2$, $\Omega_{\{l_1,l_2,l_3\}}^\circ$ lies in a single ambient subflat $A_{\{l_1,l_2,l_3\}, a_{13}(\zeta)}$);
   - whenever $e_3 \ge e_{\mathrm{sh}} + 2$, $\tau_{l_3}(x) = \zeta_{13}(\zeta)\tau_{l_1}(x)$ is pointwise locked on $\Omega_{\{l_1,l_2,l_3\}}^\circ(\zeta)$ and $\hat{c}_{12}(\zeta) + \zeta_{13}(\zeta)c_{l_3} \in \varpi^{-e_{\mathrm{sh}}} R$.
2. **(Complete $\delta \ge 3$ Extinction, Exchange, and Composite Collapse):** For $\mathcal{T}_3^{\ge 3}(l_1, l_2) = \{l_3 \in \mathcal{T}_3(l_1, l_2) : e_1 - e_3 \ge 3\}$:
   - if $e_{\mathrm{diff}}(l_1, l_2) \le e_{\mathrm{sh}}$ (including all pairs with $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ and all component-linked coherent pairs, `S2682`), then $\mathcal{T}_3^{\ge 3}(l_1, l_2) = \emptyset$;
   - if $e_{\mathrm{diff}}(l_1, l_2) \in \{e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2\}$ and $\{l_1, l_2\}$ are connected in $G_{\mathrm{deep}}$, all $\delta \ge 3$ 3-cells are eliminated at zero cost by `S2880`;
   - if $e_{\mathrm{diff}}(l_1, l_2) \ge e_{\mathrm{sh}} + 3$, then $C_{\{l_1,l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} = \emptyset$, $Q_{12}(\zeta_{12}) \setminus (U_{\le T_*} \cup \mathrm{Ov}_4(H_{\mathrm{deep}})) = \bigsqcup_{l_3 \in \mathcal{T}_3^{\ge 3}(l_1, l_2)} \Omega_{\{l_1,l_2,l_3\}}^\circ$, and when $Q_{12}(\zeta_{12}) = H_{12}^{\mathrm{even}}$ is an affine flat ($r_{12} = 0$, $\dim H_{12}^{\mathrm{even}} > T_*$), a single composite piece on $H_{12}^{\mathrm{even}}$ plus anchor shift on unlinked $l_3 \in \mathcal{T}_3^{\ge 3}(l_1, l_2)$ eliminates all such $\delta \ge 3$ 3-cells simultaneously at zero cost.

## Proof Summary

On $Q_{12}(\zeta)$, $\tau_{l_2}(x) = \zeta\tau_{l_1}(x)$ holds by definition, collapsing the 3-cell sum to the 2-term relation $\hat{c}_{12}(\zeta)\tau_{l_1}(x) + c_{l_3}\tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Ultrametricity and `S2342(2)` lock the parity mod $\varpi$ and the full phase mod $\varpi^2$, while `S2682` and `S2880` yield the $\delta \ge 3$ trichotomy. See Theorem 3.1 of `attacks/round31-argon/36-leader-pair-absorption-k3-k5.md`.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R11.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R11.md`): Wrong. $\mu_4$ is trivial mod $\varpi$, so the parity lock needs $e_3\ge e_{\mathrm{sh}}+2$ and the phase lock $e_3\ge e_{\mathrm{sh}}+3$. Explicit counterexamples at the sealed boundaries. Clause 2 holds. |
- 2026-10-30 attacks/round35-repair/W2-E-report.md: Wrong; parity threshold rises to $e_3\ge e_{\mathrm{sh}}+2$, phase to $e_3\ge e_{\mathrm{sh}}+3$, sharp by R11's gadgets; successors S3871, S3872, S3873.
- 2026-10-30 attacks/round35-repair/W2-L-report.md: prose mention of S2641; phases are S2401.
