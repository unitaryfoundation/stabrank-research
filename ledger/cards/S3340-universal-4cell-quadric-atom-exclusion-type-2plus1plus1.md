---
id: S3340
title: Universal 4-Cell Quadric-Atom Exclusion on Type 2+1+1 Cells
kind: theorem
status: deprecated
referees: []
priority: high
tags: [gaussian-integers, symplectic-geometry, quadric-atoms, 4-overlap, bent-cover, valuation-stratification]
uses: [S2680, S2683, S2860, S2861, S2941, S3840]
related: [S0023, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
superseded_by: S3681
statement_sha: 717720c61c29928e
---

## Statement

Let $T = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a Type $(2+1+1)$ $4$-tuple with valuations $e_1 = e_2 > e_3 > e_4 \ge e_{\mathrm{sh}} + 1$, and define the step gaps $\delta_{13} := e_1 - e_3 \ge 1$ and $\delta_{34} := e_3 - e_4 \ge 1$. On $A_{1234} = \bigcap_{j=1}^4 A_{l_j}$, equip each pair $(i, j)$ with its canonical $\mathbb{F}_2$-linear phase differential $\ell_{ij}(x) \in \mathbb{F}_2$ and quadratic residue character $\beta_{12}(x) \in \mathbb{F}_2$ on $A_{12}$, so that on $A_{12}$ the two top-shell quadric atoms are
$$
Q_{12}(+1) = \{x \in A_{12} : \ell_{12}(x) = 0,\ \beta_{12}(x) = 0\}, \qquad Q_{12}(-1) = \{x \in A_{12} : \ell_{12}(x) = 0,\ \beta_{12}(x) = 1\}.
$$
Then on the pure $4$-cell $\Omega_T^\circ = \{x \in \Omega : T_{\mathrm{deep}}(x) = T\} \subseteq A_{1234}$:

1. **Gap $\delta_{13} = 1$ (Adjacent-Subleader Regime):** Every $x \in \Omega_T^\circ$ satisfies the coupled linear-quadratic lock
   $$
   \ell_{12}(x) = 1, \qquad \beta_{12}(x) \oplus \ell_{13}(x) = \begin{cases} 1 & \text{if } \delta_{34} = 1, \\ 0 & \text{if } \delta_{34} \ge 2. \end{cases}
   $$
   In particular, $\Omega_T^\circ \cap (Q_{12}(+1) \cup Q_{12}(-1)) = \emptyset$.

2. **Gap $\delta_{13} = 2$ (Second-Subleader Regime):** Every $x \in \Omega_T^\circ$ satisfies $\ell_{12}(x) = 0$ and $\beta_{12}(x) = 0$, so
   $$
   \Omega_T^\circ \subseteq Q_{12}(+1) \cap A_{1234} \qquad \text{and} \qquad \Omega_T^\circ \cap Q_{12}(-1) = \emptyset.
   $$
   Furthermore, if $\delta_{34} = 1$, then $\Omega_T^\circ$ is additionally locked to the affine hyperplane $\gamma_{12}(x) \oplus \ell_{13}(x) = 1$, where $\gamma_{12}(x) \in \mathbb{F}_2$ is the $\varpi^3$-level lift bit of $u_{l_1}(x) + u_{l_2}(x) = \varpi^{1+\ell_{12}(x)}(1 + 2\beta_{12}(x) + 2\varpi\gamma_{12}(x)) \pmod{\varpi^4}$.

3. **Gap $\delta_{13} \ge 3$ (Deep-Subleader Regime):** Every $x \in \Omega_T^\circ$ satisfies $\ell_{12}(x) = 0$ and $\beta_{12}(x) = 1$, so
   $$
   \Omega_T^\circ \subseteq Q_{12}(-1) \cap A_{1234} \qquad \text{and} \qquad \Omega_T^\circ \cap Q_{12}(+1) = \emptyset.
   $$

## Proof Summary

Multiplying the deep/shallow balance identity $\sum_{j=1}^4 \varpi^{e_1 - e_j} u_{l_j}(x) \equiv 0 \pmod{\varpi^{e_1 - e_{\mathrm{sh}}}}$ by $u_{l_1}(x)^{-1} \in R^\times$ yields $1 + u_{l_2}/u_{l_1} + \varpi^{\delta_{13}} u_{l_3}/u_{l_1} + \varpi^{\delta_{13}+\delta_{34}} u_{l_4}/u_{l_1} \equiv 0 \pmod{\varpi^3}$. Substituting the canonical mod-$\varpi^3$ expansion $1 + u_{l_2}/u_{l_1} \equiv \varpi(1 + \ell_{12}) + \varpi^2(\ell_{12} + \beta_{12}) + \varpi^3 \beta_{12} \pmod{\varpi^4}$ and reading off the coefficients of $\varpi^1$ and $\varpi^2$ over $\mathbb{F}_2$ in each gap regime $(\delta_{13}, \delta_{34})$ directly forces the stated linear-quadratic equations on $\Omega_T^\circ$.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): verdict Overclaimed: parts 1,3 and half of 2 correct; $\gamma_{12}$ "$\varpi^3$-lift" unproved with wrong valuation
- 2026-10-30 attacks/round35-repair/succ-05a-report.md: parts 1, 2 first sentence and 3 are S3681 at $m=4$, true as sealed; only the ill-defined $\gamma_{12}$ clause fails.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
