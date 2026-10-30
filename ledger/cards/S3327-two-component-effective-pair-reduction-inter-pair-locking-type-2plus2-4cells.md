---
id: S3327
title: Two-Component Effective Pair Reduction and Inter-Pair Locking for Type 2+2 and Type 4 Deep 4-Cells
kind: theorem
status: refuted
referees: []
priority: high
tags: [round32, unit-pivot, 4-cell, type-2plus2, type-4, pair-reduction, parity-injectivity]
uses: [S3002, S3003, S3750, S3923, S3925]
related: [S3328, S3329, S3332]
proofs: [attacks/round32-krypton/04-unit-pivot-234-hypergraph-forest-collapse-k5-k7.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3664
statement_sha: d1484767b35079e6
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\} \subset [L]$ be a deep 4-cell of Type $(2+2)$ ($e_1 = e_2 > e_3 = e_4 \ge e_{\mathrm{sh}} + 3$) or Type $(4)$ ($e_1 = e_2 = e_3 = e_4 \ge e_{\mathrm{sh}} + 3$, after choosing a pairing $((l_1, l_2), (l_3, l_4))$ on each realized pairing sector of $\Omega_T^\circ$). Partition $\Omega_T^\circ \cap \Lambda_k$ into intra-pair branch slices
$$
\Omega_{T,(b_1,b_2)}^\circ := \Omega_T^\circ \cap Q_{12}(\zeta_{b_1}) \cap Q_{34}(\zeta_{b_2}), \qquad (b_1, b_2) \in \{1, 2\}^2,
$$
where $\tau_{l_2}(x) = \zeta_{b_1}\tau_{l_1}(x)$ and $\tau_{l_4}(x) = \zeta_{b_2}\tau_{l_3}(x)$ with $\zeta_{b_1}, \zeta_{b_2} \in \mu_4$. Set the effective pair coefficients
$$
c_{12}^{(b_1)} := c_{l_1} + \zeta_{b_1} c_{l_2} = \varpi^{-e_{12}(b_1)} u_{12}^{(b_1)}, \qquad c_{34}^{(b_2)} := c_{l_3} + \zeta_{b_2} c_{l_4} = \varpi^{-e_{34}(b_2)} u_{34}^{(b_2)},
$$
where $e_{12}(1) \le e_1 - 2$, $e_{12}(2) = e_1 - 1$, $e_{34}(1) \le e_3 - 2$, $e_{34}(2) = e_3 - 1$. On $\Omega_{T,(b_1,b_2)}^\circ$, the 4-cell congruence collapses to the **2-component congruence**
$$
c_{12}^{(b_1)} \tau_{l_1}(x) + c_{34}^{(b_2)} \tau_{l_3}(x) \in \varpi^{-e_{\mathrm{sh}}} R.
$$
Consequently, setting $e_{\mathrm{eff}}(b_1, b_2) := \max\bigl(e_{12}(b_1), e_{34}(b_2)\bigr)$:

1. **Valuation-Mismatch Extinction:** If $e_{\mathrm{eff}}(b_1, b_2) \ge e_{\mathrm{sh}} + 1$ and $e_{12}(b_1) \ne e_{34}(b_2)$, then $\Omega_{T,(b_1,b_2)}^\circ \cap \Lambda_k = \emptyset$. Thus any realized coupled slice with $e_{\mathrm{eff}} \ge e_{\mathrm{sh}} + 1$ requires **exact effective valuation matching** $e_{12}(b_1) = e_{34}(b_2) = e_{\mathrm{eff}}$. In particular, if $b_1 = 2$ ($e_{12}(2) = e_1 - 1 \ge e_3$), a coupled slice requires $e_3 = e_1$ (Type $(4)$) and $b_2 = 2$; hence on Type $(2+2)$ ($e_1 > e_3$), **every realized branch has $b_1 = 1$** ($c_{l_1} + \zeta_1 c_{l_2} \in \varpi^{-e_3} R$).
2. **Doubly Coherent Uncoupled Regime ($e_{\mathrm{eff}}(b_1, b_2) \le e_{\mathrm{sh}}$):** This holds only for $(b_1, b_2) = (1, 1)$ when both $c_{12}^{(1)}, c_{34}^{(1)} \in \varpi^{-e_{\mathrm{sh}}} R$, so $\{l_1, l_2\}$ and $\{l_3, l_4\}$ are independently shallow-congruent 2-cells.
3. **Deep Coupled Regime ($e_{12}(b_1) = e_{34}(b_2) = e_{\mathrm{eff}} \ge e_{\mathrm{sh}} + 3$):** By `S3002`, $\Omega_{T,(b_1,b_2)}^\circ \cap \Lambda_k$ is nonempty only if $c_{12}^{(b_1)} + \eta_{b_1,b_2} c_{34}^{(b_2)} \in \varpi^{-(e_{\mathrm{eff}}-2)} R$ for the unique $\eta_{b_1,b_2} \in \mu_4$ with $\eta_{b_1,b_2} u_{34}^{(b_2)} \equiv i u_{12}^{(b_1)} \pmod 2$, and $\tau_{l_3}(x) = \eta_{b_1,b_2}\tau_{l_1}(x)$ is locked on $\Omega_{T,(b_1,b_2)}^\circ \cap \Lambda_k$ (or splits into two sub-branches $\eta_{b_1,b_2}^{(1)}, \eta_{b_1,b_2}^{(2)} = i\eta_{b_1,b_2}^{(1)}$ at $e_{\mathrm{eff}} = e_{\mathrm{sh}} + 3$). On Type $(2+2)$, the parity map $(b_1, b_2) \mapsto (\tilde{\lambda}_{l_2} - \tilde{\lambda}_{l_1}, \tilde{\lambda}_{l_4} - \tilde{\lambda}_{l_3}, \tilde{\lambda}_{l_3} - \tilde{\lambda}_{l_1}) \bmod 2 \in \mathbb{F}_2^3$ is **injective** across all realized coupled branches.
4. **Boundary Coupled Regime ($e_{12}(b_1) = e_{34}(b_2) = e_{\mathrm{eff}} \in \{e_{\mathrm{sh}} + 1, e_{\mathrm{sh}} + 2\}$):** Both effective pair coefficients already satisfy $c_{12}^{(b_1)}, c_{34}^{(b_2)} \in \varpi^{-(e_{\mathrm{sh}}+2)} R$.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 04, Agent 04): branch partition covers 4 of 16 atoms; "unique $\eta$ mod 2" ill-posed

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-04-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-04-report.md: branch index covers 4 of 16 atoms, and $\eta$ mod 2 is ill-posed, with a spurious $i$.
- 2026-10-30 attacks/round35-repair/W2-H-report.md mapping: S3081 to S3750, S3923, S3083 to S3925.
