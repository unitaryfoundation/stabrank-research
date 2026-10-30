---
id: S3341
title: Universal 4-Cell Quadric-Atom Exclusion on Type 2+2 Cells
kind: theorem
status: refuted
referees: []
priority: high
tags: [gaussian-integers, symplectic-geometry, quadric-atoms, 4-overlap, bent-cover, valuation-stratification]
uses: [S2680, S2683, S2860, S2861, S2941, S3340, S3840]
related: [S0023, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3682
statement_sha: ea74df42ca3e7180
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a Type $(2+2)$ $4$-tuple with valuations $e_1 = e_2 > e_3 = e_4 \ge e_{\mathrm{sh}} + 1$, and let $\delta := e_1 - e_3 \ge 1$. Let $\ell_{12}, \beta_{12}$ be the linear and quadratic phase invariants of the top leader pair $\{l_1, l_2\}$ on $A_{12}$, and let $\ell_{34}(x) \in \mathbb{F}_2$ be the linear phase differential of the subleader pair $\{l_3, l_4\}$ on $A_{34}$. Then on the pure $4$-cell $\Omega_T^\circ$:

1. **Gap $\delta = 1$ (Adjacent Subleader Pair):** Every $x \in \Omega_T^\circ$ satisfies
   $$
   \ell_{12}(x) = 0 \qquad \text{and} \qquad \beta_{12}(x) \oplus \ell_{34}(x) = 1.
   $$
   Consequently, $\Omega_T^\circ$ splits across the two quadric atoms of $A_{12}$ strictly along the subleader parity hyperplane $\ell_{34}(x)$:
   $$
   \Omega_T^\circ \cap Q_{12}(+1) \subseteq \{\ell_{34}(x) = 1\}, \qquad \Omega_T^\circ \cap Q_{12}(-1) \subseteq \{\ell_{34}(x) = 0\}.
   $$
   Furthermore, if $e_3 = e_4 \ge e_{\mathrm{sh}} + 2$, the $\varpi^3$-level balance enforces the coupled secondary quadratic lock:
   - On the branch $\beta_{12}(x) = 1, \ell_{34}(x) = 0$: $\gamma_{12}(x) \oplus \beta_{34}(x) = 0$.
   - On the branch $\beta_{12}(x) = 0, \ell_{34}(x) = 1$: $\gamma_{12}(x) \oplus \beta_{34}(x) \oplus \ell_{13}(x) = 0$.

2. **Gap $\delta \ge 2$ (Separated Subleader Pair):** Every $x \in \Omega_T^\circ$ satisfies $\ell_{12}(x) = 0$ and $\beta_{12}(x) = 1$, so
   $$
   \Omega_T^\circ \subseteq Q_{12}(-1) \cap A_{1234} \qquad \text{and} \qquad \Omega_T^\circ \cap Q_{12}(+1) = \emptyset.
   $$
   In addition, when $\delta = 2$, $\Omega_T^\circ$ is locked at the $\varpi^3$-level to $\gamma_{12}(x) \oplus \ell_{34}(x) = 1$.

## Proof Summary

Dividing the 4-term deep/shallow congruence by $u_{l_1}(x)$ and grouping both the top pair $(l_1, l_2)$ and the subleader pair $(l_3, l_4)$ gives $(1 + u_{l_2}/u_{l_1}) + \varpi^\delta (u_{l_3}/u_{l_1})(1 + u_{l_4}/u_{l_3}) \equiv 0 \pmod{\varpi^{e_1 - e_{\mathrm{sh}}}}$. Since $1 + u_{l_4}/u_{l_3} \equiv \varpi(1 + \ell_{34}) + \varpi^2(\ell_{34} + \beta_{34}) \pmod{\varpi^3}$ has valuation $\ge 1$, the subleader pair contributes only at order $\varpi^{\delta+1}$. Comparing coefficients of $\varpi^1, \varpi^2, \varpi^3$ over $\mathbb{F}_2$ yields $\ell_{12} = 0$ in all cases, $\beta_{12} \oplus \ell_{34} = 1$ for $\delta = 1$, and $\beta_{12} = 1$ for $\delta \ge 2$, along with the stated $\varpi^3$-level locks.

## Evidence

- 2026-10-29 refuted by the coordinator referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): drops $e_1\ge e_{\mathrm{sh}}+3$; counterexample at $e_3=e_4=e_{\mathrm{sh}}+1$ ($\omega=1,1,1$)

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-05a-report.md`, under this card.

## History

- 2026-10-29 status set to `refuted` after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`): verdict Wrong. A corrected successor card should cite this one under `superseded_by` when written.
- 2026-10-30 attacks/round35-repair/succ-05a-report.md: $\delta=1$ lock false at $e_3=e_{\mathrm{sh}}+1$ (S3689); $\gamma_{12}$ clauses ill-defined, replaced by the constant bit $\rho_{12}$ at $e_3\ge e_{\mathrm{sh}}+3$.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
