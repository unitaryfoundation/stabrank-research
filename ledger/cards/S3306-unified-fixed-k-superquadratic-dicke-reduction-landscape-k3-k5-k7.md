---
id: S3306
kind: theorem
status: deprecated
referees: []
title: "Unified Fixed-k Super-Quadratic Dicke Reduction Landscape across k in {3, 5, 7} (Round 31 Argon, Agent 48)"
tags:
  - dicke-states
  - synthesis-landscape
  - fixed-k3
  - fixed-k5
  - fixed-k7
  - wave4-synthesis
uses:
  - S3300
  - S3301
  - S3302
  - S3303
  - S3304
  - S3305
related:
  - S0023
  - S0045
  - S0351
  - S0622
  - S3103
proofs: [attacks/round32-krypton/03-three-regime-cone-swap-rest-on-ov4-k7.md]
superseded_by: S3641
statement_sha: d018aac23a0c836a
---

## Statement

Across all three fixed odd weights $k \in \{3, 5, 7\}$, the Wave 4 synthesis (`S3300`–`S3305`) establishes a unified three-stage reduction to `S0023` ($\chi(D^n_k) = \omega(n^2)$):

1. **Stage 1 (Shifted-Cutoff Low-Order Forest Collapse):**
   - At $k = 3$ ($e_{\mathrm{cut}} = 1$): all 2-cells collapse into $\mathrm{Ov}_3(H_{\ge 1})$ (`S2890`).
   - At $k = 5$ ($e_{\mathrm{cut}} = 1$): all 2-cells and 3-cells collapse into $\mathrm{Ov}_4(H_{\ge 2})$ at zero high-hull crosstalk (`S3090`).
   - At $k = 7$ ($e_{\mathrm{cut}} = 2$): all 2-cells and 3-cells in $F_{\le 2}$, all high-hull 4-cells on $\mathrm{Ov}_4 \setminus \mathrm{Ov}_5$, all domino-linked 4-cells, and all low-triple 4-cells collapse into $\mathcal{E}_4^{\mathrm{pruned}}(H)$ (`S3302`–`S3304`).
2. **Stage 2 (Origin-Agnostic Subcube Cascade & Simultaneous Regime I + II Elimination, `S3300`):**
   For cascade depth $R = 0$ at $k = 3$ ($\tilde{\Omega}(n^3)$), $R \le 1$ at $k = 5$ ($\tilde{\Omega}(n^{5/2})$), and $R \le 2$ at $k = 7$ ($\tilde{\Omega}(n^{7/3})$), **both** the pure free-cone overlap $\mathrm{Ov}_\mu^{\mathrm{cone}}$ (Regime I) **and** the shifted free-cone overlap $\mathrm{Ov}_\mu^{\mathrm{shift}}$ (Regime II) are unconditionally bounded by $\le (\delta_0 + o(1))\binom{n_R}{k}$ on $\mathcal{Q}_R$.
3. **Stage 3 (Free-Cone-Free Hull Quotient Code & Grassmannian Core, `S3301`, `S3305`):**
   The residual obstruction is confined exclusively to the free-cone-free Regime-III core ($s_0 = 0$) where the Steiner degree-drop bound (`S3142`, `S3301`) and Point-Anchored Grassmannian Slicing (`S3204`–`S3206`) apply.

### Reference

`attacks/round32-krypton/03-three-regime-cone-swap-rest-on-ov4-k7.md`, Section 6.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 02 and 03, Agents 02 and 03): verdict Overclaimed: a landscape table, conditional column presented as established
- 2026-10-30 attacks/round35-repair/succ-0203-report.md: landscape restating S3302-S3305, conditional column not established, and Stage 2 unconditional needs the $s_1$ cap, which has no source.
