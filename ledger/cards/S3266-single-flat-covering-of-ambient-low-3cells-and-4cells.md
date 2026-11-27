---
id: S3266
title: Single-Flat Covering of Surviving Ambient-Low 3-Cells and 4-Cells
kind: theorem
status: deprecated
referees: []
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [Dicke, general-k, ambient-subflat, single-flat-cover, 3-cells, 4-cells]
uses: [S0620, S2943, S3000, S3262, S3264, S3265, S3840, S3872]
related: [S0622, S2107, S3103, S3105]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S3626
statement_sha: 451ab27d8e9715e0
---

## Statement

After applying the ambient telescoping web $\widetilde{G}_H^{(2,[3,4]\text{-amb-hi})}$ (with reduced-equation 4-cell subflats $\widetilde{A}_{T,a}$ from `S3264` and `S3265`):
1. **(Surviving 3-cells):** Every surviving 3-cell $S \in \binom{H_{\mathrm{deep}}}{3}$ satisfies
   $$\dim A_{123} \le T_*^{(3)} + 1 \quad (\text{and } \dim A_{123} \le T_*^{(3)} \text{ if } \delta_S \ge 2),$$
   and its surviving locus $\Omega_S^{\circ,\mathrm{surv}} \subseteq A_{123}$ is covered by the **single affine flat** $H_S^{\mathrm{lock}} := \{x \in A_{123} : z_2(x) = b_{12}^0\} \subseteq A_{123}$ of dimension $\le T_*^{(3)} + 1$ (and $\le T_*^{(3)}$ whenever $z_2$ is non-constant on $A_{123}$ or $\delta_S \ge 2$).
2. **(Surviving 4-cells):** Every surviving 4-cell $T \in \binom{H_{\mathrm{deep}}}{4}$ satisfies
   $$\dim A_{1234} \le \begin{cases} T_*^{(4)} + 2 & \text{if } T \text{ is an } H_4 \text{ 4-oval with } \delta_T \ge 3, \\ T_*^{(3)} + 2 & \text{if } T \text{ is non-}H_4 \text{ with } \delta_T \ge 2, \\ T_*^{(3)} + 1 & \text{if } T \text{ is Type } (2+2) \text{ or } (2+1+1) \text{ with } \delta_T \ge 2, \end{cases}$$
   and its surviving locus $\Omega_T^{\circ,\mathrm{surv}} \subseteq A_{1234}$ is covered by the **single affine flat** $H_T^{\mathrm{lock}} := \{x \in A_{1234} : L_{\mathrm{lock}}(x) = c_{\mathrm{lock}}(T)\} \subseteq A_{1234}$ of dimension $\le \dim A_{1234}$ (and $\dim A_{1234} - 1$ whenever $L_{\mathrm{lock}}$ is non-constant on $A_{1234}$).
3. **(Removal of the $2^{m-1}$ parity-fibre factor):** Covering each surviving cell by the single flat $H_S^{\mathrm{lock}}$ or $H_T^{\mathrm{lock}}$ eliminates the $4\binom{M}{3}$ and $8\binom{M}{4}$ parity-fibre multiplicity factors in `S2942` and `S3105`.

## Proof Summary

By `S3000` and `S3001`, any 3-cell $S$ has $\Omega_S^\circ \subseteq H_S^{\mathrm{lock}}$, and $H_S^{\mathrm{lock}}$ is partitioned into at most two ambient phase subflats $A_{S,(0,b_{12}^0,a_3)}$ ($a_3 \in \mathbb{F}_2$) of codimension $\le 1$ in $H_S^{\mathrm{lock}}$; if $\dim H_S^{\mathrm{lock}} \ge T_*^{(3)} + 2$, both subflats have dimension $> T_*^{(3)}$ and are eliminated. Similarly, for any 4-cell $T$, $\Omega_T^\circ \subseteq H_T^{\mathrm{lock}} \subseteq A_{1234}$, and `S3264` and `S3265` bound $\dim A_{1234}$ whenever $T$ is not completely eliminated. See Theorem 5.4 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): verdict Overclaimed: 3-cell cap $T_*^{(3)}+1$ contradicts its own proof, S3000(2) and S3272 ($+2$)
- 2026-10-30 attacks/round35-repair/succ-01-report.md: cap $T^{(3)}+1$ wrong for these webs, true cap $+2$; single-flat covering is inside the proof of S3625.
- 2026-10-30 attacks/round35-repair/W2-D-report.md open items: S2942 re-pointed to S3840.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S3001 re-pointed to S3872; card already stated; one parity per atom only from depth $e_{\mathrm{sh}}+2$, so it must add that hypothesis.
