---
id: S3353
title: Master Symplectic Rank Trichotomy on 4-Way Intersections
kind: theorem
status: refuted
referees: []
priority: high
tags: [gaussian-integers, symplectic-geometry, rank-trichotomy, 4-overlap, 5-overlap, spanning-forest]
uses: [S2680, S2683, S2860, S2941, S3346, S3350, S3352, S3681, S3683, S3690, S3840, S3750, S3926]
related: [S0023, S0045, S0351, S2107, S3103]
proofs: [attacks/round32-krypton/05-symplectic-lagrangian-ov4-ov5-cascade.md]
date: 2026-10-26
round: attacks/round32-krypton
statement_sha: c9001ef841da785f
---

## Statement

Fix $k \ge 3$. Every $4$-tuple $T_4 = \{l_1, l_2, l_3, l_4\} \in \binom{H_{\mathrm{deep}}}{4}$ with top valuation tier of size $2$ ($e_1 = e_2 > e_3 \ge e_4 \ge e_{\mathrm{sh}} + 1$) falls into exactly one of three mutually exclusive and exhaustive structural regimes on $A_{1234}$:

1. **Regime I — Non-Isotropic Bent $4$-Cell ($\mathrm{rank}(\omega_{12}|_{V_{1234} \cap \ker \ell_{12}}) = 2r^{(4)} \ge 2$, which holds automatically whenever $\mathrm{codim}_{A_{12}}(A_{1234}) < r_{12}$):**
   - By Theorems `S3340`–`S3341` and `S3343`, $\Omega_{T_4}^\circ$ is confined to a single non-degenerate quadric level set $Q_{T_4}^{\mathrm{act}} \subseteq H_{T_4} \subseteq A_{1234}$, and at least $\frac{1}{2}(1 - 2^{-r^{(4)}})|A_{1234}| \ge \frac{1}{4}|A_{1234}|$ is forced into $U_{\le 3} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$.
   - Any $1$-flat cover of $\Omega_{T_4}^\circ$ avoiding $Q_{T_4}^{\mathrm{forb}}$ requires at least $2^{r^{(4)}}$ isotropic subflats of codimension $\ge r^{(4)} + 1$ in $A_{1234}$.

2. **Regime II — Isotropic Phantom $4$-Cell ($\mathrm{rank}(\omega_{12}|_{V_{1234} \cap \ker \ell_{12}}) = 0$, so $\mathrm{codim}_{A_{12}}(A_{1234}) \ge r_{12}$, and $\sum_{j=1}^4 \zeta_j c_{l_j} \notin \varpi^{-e_{\mathrm{sh}}} R$ on $Q_{T_4}^{\mathrm{act}}$):**
   - By Theorem `S3350`(2), $\Omega_{T_4}^\circ = \emptyset$: the pure $4$-cell is $100\%$ empty (phantom), contributes **zero** to the $1$-flat cover cost, and $100\%$ of $\Omega \cap A_{1234}$ lies in $U_{\le 3} \cup \mathrm{Ov}_5(H_{\mathrm{deep}})$.

3. **Regime III — Isotropic Locked $4$-Cell ($\mathrm{rank}(\omega_{12}|_{V_{1234} \cap \ker \ell_{12}}) = 0$, so $\mathrm{codim}_{A_{12}}(A_{1234}) \ge r_{12}$, and $\sum_{j=1}^4 \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$ on $Q_{T_4}^{\mathrm{act}}$):**
   - By Theorems `S3348`, `S3350`(3), and `S3351`, the active slice $Q_{T_4}^{\mathrm{act}}$ is an exact affine subspace of codimension $\ge r_{12} + 1$ in $A_{12}$, its $4$-cell discrepancy $\Delta_{T_4}(x)$ vanishes identically modulo $\varpi^{-e_{\mathrm{sh}}} R$ under the $2$–$3$–$4$ spanning-forest exchange on pairwise intersections $B_{l_1 l_j}(\zeta_j)$ at **zero $4$-way flat cost**, and every pure $5$-cell $\Omega_{T_4 \cup \{l_5\}}^\circ$ is **$100\%$ extinct** on $Q_{T_4}^{\mathrm{act}}$ (leapfrogging directly to $\mathrm{Ov}_6(H_{\mathrm{deep}})$).

## Proof Summary

Every 4-way intersection $A_{1234}$ either has $\mathrm{rank}(\omega_{12}|_{V_{1234} \cap \ker \ell_{12}}) = 2r^{(4)} \ge 2$ (Regime I) or $\mathrm{rank}(\omega_{12}|_{V_{1234} \cap \ker \ell_{12}}) = 0$, in which case `S3350`(1) forces $\mathrm{codim}_{A_{12}}(A_{1234}) \ge r_{12}$. In the isotropic case, `S3349`(1) makes $Q_{T_4}^{\mathrm{act}}$ an affine subspace on which the relative phase tuple $\boldsymbol{\zeta}$ is constant; depending on whether $\sum_{j=1}^4 \zeta_j c_{l_j} \in \varpi^{-e_{\mathrm{sh}}} R$ fails or holds, `S3350`(2) and `S3350`(3)/`S3351` yield Regime II and Regime III respectively.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/succ-05a-report.md`, under this card.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 05, Agent 05): verdict Overclaimed: "exactly one regime per $T_4$" false (lock is per atom); inherits S3343(2)
- 2026-10-30 attacks/round35-repair/succ-05a-report.md: Regime I false at $e_3=e_{\mathrm{sh}}+1$ (S3689 $m=4$), exactly one regime false as the lock is per atom; regimes II, III rest on S3350, S3351.
- 2026-10-30 attacks/round35-repair/succ-05b-report.md: Regime I bullets go to S3683 and the weaker S3690, but Regime III's vanishing discrepancy and absorption are S3348(3) and S3351, both false.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
- 2026-10-30 attacks/round35-repair/W2-G-report.md: S3060 re-pointed to S3750, S3061 to S3926, which hold the four-branch lock and the sibling law.
