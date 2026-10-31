---
id: S3303
kind: theorem
status: deprecated
referees: []
title: "Fixed-k=7 Active 4-Cell Hull Steiner Degree-Drop and Heavy Hub Ov_5/Ov_6 Absorption (Round 31 Argon, Agent 48)"
tags:
  - dicke-states
  - fixed-k7
  - hub-absorption
  - steiner-degree-drop
  - wave4-synthesis
uses: [S3025, S3042, S3142, S3163, S3650, S3898, S3899, S3967]
related: [S0023, S0622, S3103, S3626, S3967]
proofs: [attacks/round32-krypton/03-three-regime-cone-swap-rest-on-ov4-k7.md]
superseded_by: S3967
statement_sha: 18a2ecfdf7c6024f
---

## Statement

At $k = 7$ under the pruned 4-cell stratification of `S3302`:

1. **Heavy Pair & Triple Hub Absorption into $\mathrm{Ov}_5 / \mathrm{Ov}_6$ (`S3025`):** For every high-dimension leader pair $A_{12}$ ($\dim A_{12} > T_*$) or high-dimension leader triple $A_{123}$ ($\dim A_{123} > d_3^*$) whose incident relative hyperplanes have bounded hub degree $\Delta_{\mathrm{hub}} \le 2$, the degree-2 elementary symmetric polynomial on the incident hub hyperplanes has total even degree $\le 6 < 7$ on $A_{12}$ and $A_{123}$, absorbing all 3-cells on $A_{12}$ into $\mathrm{Ov}_5(H_{\ge 1})$ and all 4-cells on $A_{123}$ into $\mathrm{Ov}_6(H_{\ge 1})$ at linear piece cost $\le M \cdot D_7(T_*)$.
2. **Active 4-Cell Hull Free-Cone Compression & Steiner Degree-Drop Bound (`S3044`, `S3144`, `S3301`):** For every remaining realized active 4-cell $T_4 \in \mathcal{N}_4^{\mathrm{real}}(H_{\ge 1})$, passing to its free-cone-free 7-layer hull $W_{T_4}^{(7)} = \mathrm{aff}(A_{T_4} \cap \Lambda_7^n)$ of dimension $d = d^{(7)}(A_{T_4})$ drops the 7-weight capacity from degree $7$ to **degree $6$** in $d$:
   $$\big|A_{T_4} \cap \Lambda_7^n\big| \le \big(r_1(W_{T_4}^{(7)}) + 3 m_2(W_{T_4}^{(7)})\big)\binom{d}{6} = \frac{7\big(r_1(W_{T_4}^{(7)}) + 3 m_2(W_{T_4}^{(7)})\big)}{d - 6}\binom{d}{7} = O\!\left(\frac{\log n}{d}\right)\binom{d}{7}.$$

### Reference

`attacks/round32-krypton/03-three-regime-cone-swap-rest-on-ov4-k7.md`, Section 4, Theorem 4.2.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 02 and 03, Agents 02 and 03): verdict Gap: mechanism attributed to S3025 absent there; (2) needs $r_1+3m_2=O(\log n)$, unproved
- 2026-10-30 attacks/round35-repair/succ-0203-report.md: stays stated, S3302 is notation only so the edge is dropped; no $\sigma_2$ step in S3025 and no cap on $r_1+3m_2$.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: S3044 to S3898, S3899; S3144 to S3967; S3301 to S3650. Stays stated: no $\sigma_2$ step, no cap on $r_1+3m_2$.
- 2026-10-31 attacks/round38-prove/P01-report.md: $\Delta_{\mathrm{hub}}$, $m_2$ undefined; four characters on a coordinate subcube refute the chain under the route's reading of remaining; S3967 (under S3966) and S3626 are the true cores.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q02.md` confirmed the rejection of the sealed text.
