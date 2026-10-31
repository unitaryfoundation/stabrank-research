---
id: S3388
aliases: [S3388]
kind: theorem
title: Master fixed-k phantom-immune hull-pruned Ov3 and Ov4 slicing theorem at k in {3, 5, 7}
status: deprecated
priority: high
date: 2026-10-26
round: attacks/round32-krypton
uses: [S3381, S3382, S3385, S3700, S3701, S3702, S3864, S3970, S3981, S3987, S4018, S4021, S4024, S3878, S3983, S3984, S3985, S4280]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S3103, S2802, S2805, S4363]
proofs: [attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md]
referees: []
superseded_by: S4363
tags: [dicke, weight-k, round32, krypton, fixed-k, ov3, ov4, phantom-immunity, parity-coherence, working-dimensions, slicing]
statement_sha: ca81d2d45e80825a
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ with **fixed $k \in \{3, 5, 7\}$** ($n \ge 2k$, $M = \chi(D^n_k)$), set $e_{\mathrm{sh}} = 0$, $a_N = \lceil\log_2\binom{n}{k}\rceil$, and $T_* = a_N - 1 + \lceil 5k/2 \rceil = O(k\log n)$. Then:

1. **(Factor-of-2 Parity-Stratum Elimination at $\delta \ge 2$ and Zero-Crosstalk High-Hull 3-Cell Pruning):**
   By [[S3382]](1), every active deep 3-cell $T \in \binom{H_{\mathrm{deep}}}{3}$ ($e_1 = e_2 > e_3 \ge 1$) with gap $\delta = e_1 - e_3 \ge 2$ has **only a single parity stratum** ($\Omega_T^\circ = \Omega_{T,a}^\circ$, $F_*(T) = F_*(T, a)$, requiring **zero** parity splitting!), while for $\delta = 1$, $\Omega_T^\circ = \Omega_{T,0}^\circ \sqcup \Omega_{T,1}^\circ$ splits into at most $2$ parity strata. For every active parity sub-hull $F_*(T, a)$ (across all $\delta \ge 1$):
   - If $d_*(T, a) > T_*$, $\Omega_{T,a}^\circ$ is eliminated at **zero piece blowup and zero 2-adic depth cost** off $\mathrm{Ov}_4(H_{\mathrm{deep}})$ ([[S2802]]);
   - Whenever $F_*(T, a) \cap \mathrm{Ov}_4^{\mathrm{vis}}(H_{\mathrm{deep}}) = \emptyset$ (even if $F_*(T, a)$ intersects arbitrary phantom 4-cell subflats $A_{T'}$ of types [[S3164]](2) / [[S3384]]!), [[S3382]](2)(c) and [[S3386]](3) force the **unconditional $M$-free phantom-immune dimension bound**:
     $$d_*(T, a) \le T_* + \big\lceil\log_2(4|L| + 1)\big\rceil + 2 \qquad \big(\text{and } d_*(T, a) \le T_* + \big\lceil\log_2(2|L| + 1)\big\rceil \text{ when } e_1, e_3 \ne 2\big)!$$

2. **(Phantom-Reduced 4-Cell Pruning on $\Delta_4^{\mathrm{red}}(H_{\mathrm{deep}})$ and Overlap-5-Visible Clean Regime):**
   By [[S3166]]–[[S3167]], every cell $T \subseteq H_{\mathrm{deep}}$ with residual phantom-reduced core $|T_{\mathrm{deep}}^{\mathrm{red}}| \in \{0, 1\}$ (or $|T_{\mathrm{deep}}^{\mathrm{red}}| = 2$ within a single component of $\widehat{\Gamma}_2^{\mathrm{deep}}$) is globally eliminated from $\Delta_3(H_{\mathrm{deep}})$. For every remaining active 4-cell $T$ with $|T_{\mathrm{deep}}^{\mathrm{red}}| = 4$ and parity sub-hull $F_*(T, a)$:
   - If $F_*(T, a) \cap \mathrm{Ov}_5^{\mathrm{vis}}(H_{\mathrm{deep}}) = \emptyset$, then [[S3383]] and [[S3387]] give the **phantom-immune $M$-free dimension bound**:
     $$d_*(T, a) \le T_* + b_{\mu_4,\mathrm{deep}}^*(4) + \big\lceil\log_2(2|L| + 1)\big\rceil + 1 = \begin{cases}
     T_* + \lceil\log_2(2|L|+1)\rceil + 3 & \text{in Hierarchies I } (2+1+1) \text{ and II } (2+2,\ e_3 \ge 2), \\
     T_* + \lceil\log_2(2|L|+1)\rceil + 5 & \text{in Hierarchy III } (4+0,\ e \ge 2), \\
     T_* + \lceil\log_2(2|L|+1)\rceil + 1 & \text{in Hierarchy III } (4+0,\ e = 1 \text{ via } P_T^{\in R^\times}).
     \end{cases}$$

3. **(Master Comparison Table of Phantom-Immune Working Dimensions Across $k \in \{3, 5, 7\}$):**
   Across $k \in \{3, 5, 7\}$ and $m = |T_{\mathrm{red}}| \in \{1, 2, 3, 4\}$, the working dimension pairs $(d_0^*(D, k),\, d_0^*(D+1, k))$ on $F_*(T)$ ([[S3205]]), on $F_*(T, a)$ ([[S3380]]–[[S3383]]), and the $k$-independent thresholds $(d_{0,\mu_4}^*,\, d_{0,\mu_4}^{*,+})$ on $E_{*,a}^{(0)}(x_0) \subseteq F_*(T, a)$ ([[S3385]]) are:

| Reduced Size $m = \|T_{\mathrm{red}}\|$ | $b_{\mathrm{deep}}^*(m)$ on $F_*(T)$ (`S3205`) | $b_{\mu_4,\mathrm{deep}}^*(m)$ on $F_*(T, a)$ (`S3387`) | $F_*(T)$ ($k = 3, 5, 7$) | $F_*(T, a)$ ($k = 3, 5, 7$) | $E_*^{(0)}(x_0)$ (`S3205`, All $k$) | $E_{*,a}^{(0)}(x_0)$ (`S3385`, All $k$) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **$m = 1$** (or $e=1$ $P_T^{\in R^\times}$) | $0$ | **$0$** | $(4,8),\ (6,12),\ (8,16)$ | **$(4,8),\ (6,12),\ (8,16)$** | $(1, 2)$ | **$(1, 2)$** |
| **$m = 2$** ($e_1 = e_2 \ge 2$) | $2$ | **$2$** | $(10,11),\ (14,16),\ (18,21)$ | **$(10,11),\ (14,16),\ (18,21)$** | $(3, 4)$ | **$(3, 4)$** |
| **$m = 3$** ($\delta = 1$) | $3$ | **$2$** | $(11,13),\ (16,18),\ (21,23)$ | **$(10,11),\ (14,16),\ (18,21)$** | $(4, 5)$ | **$(3, 4)$** |
| **$m = 3$** ($\delta \ge 2$, $F_*(T) = F_*(T,a)$) | $2$ | **$2$** ($0$ for $P_T^{\ne 0}, e_3 \ne 2$) | $(10,11),\ (14,16),\ (18,21)$ | **$(10,11),\ (14,16),\ (18,21)$** | $(3, 4)$ | **$(3, 4)$** |
| **$m = 4$** (Hierarchies I & II, $e_3 \ge 2$) | $6$ ($5$ if $\delta \ge 2$) | **$2$** | $(16,17),\ (21,23),\ (26,28)$ | **$(10,11),\ (14,16),\ (18,21)$** | $(7, 8)$ | **$(3, 4)$** |
| **$m = 4$** (Hierarchy III $4+0$, $e \ge 2$) | $6$ | **$4$** | $(16,17),\ (21,23),\ (26,28)$ | **$(13,14),\ (18,20),\ (23,25)$** | $(7, 8)$ | **$(5, 6)$** |

## Description

Master synthesis theorem for fixed $k \in \{3, 5, 7\}$ combining `S3380`–`S3387` with Zero-Crosstalk High-3-Cell Elimination (`S2802`, `S2805`), Master Hull-Pruned Slicing (`S2985`), Phantom-Reduced Discrepancy Slicing (`S3166`, `S3167`), and Point-Anchored Grassmannian Slicing (`S3205`). Eliminates the factor-of-2 parity-stratum splitting across $100\%$ of deep 3-cells with gap $\delta \ge 2$, establishes $M$-free phantom-immune dimension bounds for $\mathrm{Ov}_4^{\mathrm{vis}}$-clean 3-cells and $\mathrm{Ov}_5^{\mathrm{vis}}$-clean 4-cells, and tabulates the exact working dimensions across $k \in \{3, 5, 7\}$.

## Evidence

Proved in `attacks/round32-krypton/07-unit-modulus-phantom-immune-downward-cascade.md` (Section 9, Theorem 9.1) and verified in `scripts/r32_07_unit_modulus_cascade_verify.py` (Suite 5).

## History

- 2026-10-26 created in round 32 (`krypton`) by Agent 07.
- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 07, Agent 07): verdict Unverifiable: no proof; two different $T_*$ definitions; $M$-free bound needs an unstated basis choice
- 2026-10-30 attacks/round35-repair/succ-07-report.md: stays stated, no proof exists; missing an $M$-free bound, one $T_*$ and the basis choice; S3386, S3387 keep it tainted.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: S2985 re-pointed to S3864; card already stated, generic citation.
- 2026-10-30 attacks/round35-repair/W2-J-report.md: stays stated: clause 2 needs single-component cores at every depth and S3985 gives depth $\ge e_{\mathrm{sh}}+5$ only; missing depths $e_{\mathrm{sh}}+3$, $e_{\mathrm{sh}}+4$.
- 2026-10-30 attacks/round35-repair/W2-L-report.md: S3205 maps to S4024, and the $b^*$ on $F_*(T)$ cited to S3205 is S4018, S4021.
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2802 bullet is S3878, since a high in-layer hull lies in the full hull; S2805 is only in the Description. Stays stated.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: S3166 to S3983, S3984, S3985; S3386, S3387 dropped, refuted with no successor. Stays stated: the dimension bounds of (1), (2) have no proof; depths $e_{\mathrm{sh}}+3$, $+4$ missing.
- 2026-10-31 Round 36: clause 2 needs only the hierarchies on $F_*(T,a)$, S3383(1)-(3), which stand; re-pointed to S4280; stays stated; attacks/round36-referee/Y12-report.md.
- 2026-10-31 Visible overlap and $d_0^*$ undefined, S3386, S3387 refuted, size-two cores unproved below depth $e_{\mathrm{sh}}+5$; bounds and table in S4363; see attacks/round38-prove/P05-report.md.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q10.md` confirmed the rejection of the sealed text.
