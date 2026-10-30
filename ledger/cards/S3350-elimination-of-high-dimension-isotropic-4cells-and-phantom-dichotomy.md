---
id: S3350
title: Elimination of High-Dimension Isotropic 4-Cells and Phantom Dichotomy
kind: theorem
status: refuted
referees: []
priority: high
tags: [gaussian-integers, symplectic-geometry, isotropic-subspaces, 4-overlap, 5-overlap, phantom-dichotomy]
uses: [S2680, S2683, S2860, S2941, S3346, S3349, S2240, S3681, S3683, S3690, S3840, S3750, S3926]
related: [S0023, S0045, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: 8636d8a935a75c14
---

## Statement

Fix $k \ge 3$ and let $T_4 = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ be a $4$-tuple with top pair $e_1 = e_2 \ge e_{\mathrm{sh}} + 2$ whose quadratic residue character $\beta_{12}$ has symplectic rank $2r_{12}$ on $L_{12} = \{\ell_{12} = 0\} \subseteq A_{12}$. Let $d_{34} := \mathrm{codim}_{A_{12}}(A_{1234})$. Then $T_4$ satisfies a strict three-way dichotomy:

1. **High-Dimension Non-Isotropic Regime ($d_{34} < r_{12}$): Forced $\mathrm{Ov}_5$ Cascade or Exponential Cover Cost.**
   By Witt's theorem, no subspace of codimension $d_{34} < r_{12}$ can be totally isotropic for $\omega_{12}$. Hence $\mathrm{rank}(\omega_{12}|_{V_{1234}}) = 2r' \ge 2(r_{12} - d_{34}) \ge 2$. By Theorem `S3343`:
   - At least $\frac{1}{2}(1 - 2^{-(r_{12}-d_{34})})|A_{1234}| \ge \frac{1}{4}|A_{1234}|$ of $A_{1234}$ is forbidden on $\Omega_{T_4}^\circ$ and forced into $U_{\le T_*} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$.
   - Any $1$-flat cover of $\Omega_{T_4}^\circ$ inside $A_{1234} \setminus \mathrm{Ov}_5(H_{\mathrm{deep}})$ requires at least $2^{r_{12} - d_{34}}$ totally isotropic subflats of codimension $\ge r_{12} + 1$ in $A_{12}$.
   In particular, **high-dimension isotropic $4$-cells ($d_{34} < r_{12}$ with $\omega_{12}|_{V_{1234}} \equiv 0$) are mathematically impossible**.

2. **Low-Dimension Isotropic Regime ($d_{34} \ge r_{12}$ and $\omega_{12}|_{V_{1234}} \equiv 0$) with Un-Locked Coefficients ($\sum_{j=1}^4 \zeta_j c_{l_j} \notin \varpi^{-e_{\mathrm{sh}}} R$): Phantom $4$-Cell ($\Omega_{T_4}^\circ = \emptyset$).**
   By Theorem `S3349`(1), the relative phases $\zeta_j(x) \in \{\pm 1, \pm i\} \pmod{\varpi^3}$ are constant on each affine hyperplane atom $Q_{T_4}^{\mathrm{act}}(\boldsymbol{\zeta}) \subseteq A_{1234}$. If the coefficient tuple $(c_{l_1}, c_{l_2}, c_{l_3}, c_{l_4})$ fails the lock $\sum_{j=1}^4 \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$ of Theorem `S3345`(1) on $Q_{T_4}^{\mathrm{act}}(\boldsymbol{\zeta})$, then $\Omega_{T_4}^\circ \cap Q_{T_4}^{\mathrm{act}}(\boldsymbol{\zeta}) = \emptyset$ is a **phantom atom**: $100\%$ of $\Omega \cap Q_{T_4}^{\mathrm{act}}(\boldsymbol{\zeta})$ is forced into $U_{\le 3} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$.

3. **Low-Dimension Isotropic Regime ($d_{34} \ge r_{12}$ and $\omega_{12}|_{V_{1234}} \equiv 0$) with Locked Coefficients ($\sum_{j=1}^4 \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$): Zero-Cost Forest Collapse + Leapfrog to $\mathrm{Ov}_6$.**
   When $\sum_{j=1}^4 \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$ holds on the affine hyperplane atom $Q_{T_4}^{\mathrm{act}}(\boldsymbol{\zeta})$:
   - By Theorem `S3348`(3), the $4$-cell discrepancy $\Delta_{T_4}(x)$ vanishes modulo $\varpi^{-e_{\mathrm{sh}}} R$ on $Q_{T_4}^{\mathrm{act}}(\boldsymbol{\zeta})$ via the $2$–$3$–$4$ spanning-forest exchange on the pairwise intersections $A_{l_1 l_j}$, requiring **at most $1$ affine subflat** (or zero new $4$-way flats when absorbed into the star forest).
   - By Theorem `S3346`(4) ($m = 4$), **every pure $5$-cell $\Omega_{T_4 \cup \{l_5\}}^\circ$ is $100\%$ extinct on $Q_{T_4}^{\mathrm{act}}(\boldsymbol{\zeta})$**, and any residual point on $Q_{T_4}^{\mathrm{act}}(\boldsymbol{\zeta}) \setminus \Omega_{T_4}^\circ$ leapfrogs directly into $\mathrm{Ov}_6(H_{\mathrm{deep}})$.

## Proof Summary

On $L_{12} = \{\ell_{12} = 0\}$, $\dim(V_{12}) = 2k - 2$ and $\mathrm{rank}(\omega_{12}) = 2r_{12}$, so any totally isotropic subspace has dimension at most $(2k - 2) - r_{12}$, i.e., codimension at least $r_{12} + 1$ in $V_{12}$. Since $\mathrm{codim}_{V_{12}}(V_{1234} \cap \{\ell_{12}=0\}) \le d_{34} + 1$, total isotropy forces $d_{34} \ge r_{12}$, proving (1) via `S3343`. When $d_{34} \ge r_{12}$ and $\omega_{12}|_{V_{1234}} \equiv 0$, `S3349`(1) makes $Q_{T_4}^{\mathrm{act}}(\boldsymbol{\zeta})$ an affine subspace on which $\boldsymbol{\zeta}$ is constant; if $\sum_{j=1}^4 \zeta_j c_{l_j} \notin \varpi^{-e_{\mathrm{sh}}} R$, `S3345`(1) forces $\Omega_{T_4}^\circ \cap Q_{T_4}^{\mathrm{act}}(\boldsymbol{\zeta}) = \emptyset$ (proving (2)), whereas if $\sum_{j=1}^4 \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$, `S3348`(3) and `S3346`(4) yield zero-cost spanning-forest absorption and complete 5-cell extinction (proving (3)).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-05a-report.md`, under this card.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): verdict Overclaimed: needs $e_3<e_1$ and $+3$; inherits S3343(2); toy "$\dim V_{12}=2k-2$"
- 2026-10-30 attacks/round35-repair/succ-05a-report.md: clause 1 false at $+2$ by S3689 $m=4$, $d_{34}=0<r_{12}$, where a pure cell fills $A_{1234}$; clause 3 waits on the S3348(3) successor.
- 2026-10-30 attacks/round35-repair/succ-05b-report.md: clause 3 first bullet is S3348(3), with $\Delta_{T_4}=c_{l_1}$ realised on $\tau=(1,-1,1,-1)$; clause 1 bullets go to S3683 and the weaker S3690.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: S3060 re-pointed to S3750, S3061 to S3926, which hold the four-branch lock and the sibling law.
