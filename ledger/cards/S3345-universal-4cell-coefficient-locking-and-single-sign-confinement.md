---
id: S3345
title: Universal 4-Cell Coefficient Locking and Single-Sign Confinement
kind: theorem
status: deprecated
referees: []
priority: high
tags: [gaussian-integers, coefficient-locking, quadric-atoms, 4-overlap, 5-overlap, valuation-stratification]
uses: [S2680, S2941, S3681, S3682, S3685, S3750, S3926, S2860]
related: [S0023, S0351, S2107, S3103, S4356, S3694, S3685]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S4356
statement_sha: 35ab799961d5682f
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a $4$-tuple with valuations $e_1 \ge e_2 \ge e_3 \ge e_4 \ge e_{\mathrm{sh}} + 1$ and normalized coefficients $c_{l_j} = \varpi^{-e_j} \tau_{l_j}$ ($\tau_{l_j} \in R^\times$). On the intersection $A_{1234}$, each pair $(i, j)$ carries a relative phase variable $\zeta_{ij}(x) := u_{l_j}(x)/u_{l_i}(x) \pmod{\varpi^{e_i - e_{\mathrm{sh}}}} \in (R/\varpi^{e_i - e_{\mathrm{sh}}} R)^\times$, and on the quadric/parity slices of Theorems `S3340`–`S3344` the relative phases $\zeta_{1j}(x)$ take discrete values in $\{ \pm 1, \pm i \} \pmod{\varpi^3}$ determined by the local bits $(\ell_{1j}, \beta_{1j})$.

1. **Affine Coefficient Lock on Pure $4$-Cells:** For every point $x \in \Omega_T^\circ$, the unit vector $(u_{l_1}(x), u_{l_2}(x), u_{l_3}(x), u_{l_4}(x))$ satisfies the affine coefficient identity
   $$
   u_{l_1}(x) \left( c_{l_1} + \frac{u_{l_2}(x)}{u_{l_1}(x)} c_{l_2} + \frac{u_{l_3}(x)}{u_{l_1}(x)} c_{l_3} + \frac{u_{l_4}(x)}{u_{l_1}(x)} c_{l_4} \right) = - S_{\mathrm{sh}}(x) \in \varpi^{-e_{\mathrm{sh}}} R.
   $$
   In particular, multiplying by $\varpi^{e_1} u_{l_1}(x)^{-1} \in R^\times$, any joint phase assignment $\boldsymbol{\zeta} = (1, \zeta_2, \zeta_3, \zeta_4) \in (R/\varpi^{e_1 - e_{\mathrm{sh}}} R)^4$ realized on $\Omega_T^\circ$ must satisfy the exact coefficient lock
   $$
   \tau_{l_1} + \zeta_2 \varpi^{e_1 - e_2} \tau_{l_2} + \zeta_3 \varpi^{e_1 - e_3} \tau_{l_3} + \zeta_4 \varpi^{e_1 - e_4} \tau_{l_4} \equiv 0 \pmod{\varpi^{e_1 - e_{\mathrm{sh}}}}.
   $$

2. **Single-Sign Confinement of Subleader Phases:** Fix the top-pair state $(\ell_{12}(x), \beta_{12}(x))$ on $A_{1234}$ (which fixes $\zeta_2 \pmod{\varpi^3}$).
   - **Type $(2+1+1)$ with $\delta_{13} \in \{1, 2\}$ and $\delta_{34} = 1$:** Once $\zeta_2 \pmod{\varpi^{\delta_{13}+2}}$ is fixed on a quadric/parity atom of $A_{12}$, the congruence
     $$
     (\tau_{l_1} + \zeta_2 \tau_{l_2}) + \varpi^{\delta_{13}} \zeta_3 \tau_{l_3} + \varpi^{\delta_{13}+1} \zeta_4 \tau_{l_4} \equiv 0 \pmod{\varpi^{\delta_{13}+2}}
     $$
     uniquely locks the sign $\zeta_3 \in \{\pm 1, \pm i\} \pmod{\varpi^2}$ as a function of $(\tau_{l_1}, \tau_{l_2}, \tau_{l_3}, \tau_{l_4})$ and $\zeta_4 \pmod{\varpi}$. Specifically, switching $\zeta_3 \mapsto -\zeta_3$ shifts the left-hand side by $2 \varpi^{\delta_{13}} \zeta_3 \tau_{l_3} \equiv \varpi^{\delta_{13}+2} \not\equiv 0 \pmod{\varpi^{\delta_{13}+3}}$; and switching $\zeta_3 \mapsto \pm i \zeta_3$ shifts it by $(1 \mp i)\varpi^{\delta_{13}}\zeta_3\tau_{l_3} \equiv \varpi^{\delta_{13}+1} \pmod{\varpi^{\delta_{13}+2}}$.
   - **Type $(2+2)$ with $\delta = 1$:** On the branch $\ell_{12} = 0, \beta_{12} = 0, \ell_{34} = 1$, where $1 + \zeta_2 \equiv \varpi^2 \pmod{\varpi^3}$ and $\zeta_3 + \zeta_4 \equiv \varpi \zeta_3 \pmod{\varpi^2}$, the congruence
     $$
     (\tau_{l_1} + \zeta_2 \tau_{l_2}) + \varpi \zeta_3 (\tau_{l_3} + (\zeta_4/\zeta_3) \tau_{l_4}) \equiv 0 \pmod{\varpi^3}
     $$
     locks the relative orientation $\ell_{13}(x) \in \mathbb{F}_2$ to the single value $\gamma_{12}(x) \oplus \beta_{34}(x)$.

## Proof Summary

On $\Omega_T^\circ$, $T_{\mathrm{deep}}(x) = T$, so $\sum_{j=1}^4 c_{l_j} u_{l_j}(x) = -S_{\mathrm{sh}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$. Factoring out $u_{l_1}(x) \in R^\times$ and multiplying by $\varpi^{e_1}$ directly produces the mod-$\varpi^{e_1 - e_{\mathrm{sh}}}$ coefficient lock on $(1, \zeta_2, \zeta_3, \zeta_4)$. The single-sign confinement statements follow because $\tau_{l_j} \in R^\times$ is invertible, so perturbing $\zeta_3$ by $-1$ or $\pm i$ shifts the linear combination by an exact unit multiple of $2\varpi^{\delta_{13}} \sim \varpi^{\delta_{13}+2}$ or $\varpi^{\delta_{13}+1}$, breaking the congruence.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): verdict Gap: sign "locked mod $\varpi^2$" invisible mod $\varpi^2$; undefined $\gamma_{12}$
- 2026-10-30 attacks/round35-repair/succ-05a-report.md: stays stated as a record; clause 1 is S2240(1), clause 2 has undefined $\gamma_{12}$ and needs S3685 at $e_1\ge e_{\mathrm{sh}}+4$.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2955 in uses with no mention in the text, likely drop.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: S3060 re-pointed to S3750, S3061 to S3926, which hold the four-branch lock and the sibling law.
- 2026-10-30 Round 36: route 05 Thm 3.1 never cites S2683, and S3682 holds the Type (2+2) lock; edge dropped, status stays stated; attacks/round36-referee/Z5-report.md.
- 2026-10-30 Route 05 Thm 3.1 never cites S2862; the bits $\ell_{1j},\beta_{1j}$ of the Statement come from S2860; stays stated; attacks/round36-referee/Z8-report.md.
- 2026-10-31 attacks/round38-prove/P04-report.md: sign reading fails by example, $\gamma_{12}$ undefined, Type (2+2) congruence is automatic; clause 1 is S3694, sign lock is S4356, the Type (2+2) bullet is S3685.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q08.md` confirmed the rejection of the sealed text.
