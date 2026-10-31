---
id: S3267
title: Low-Triple 4-Cell Absorption and Triple-Hub Full-Support Promotion on Ov_4
kind: theorem
status: deprecated
referees: []
priority: high
date: 2026-10-26
round: attacks/round32-krypton
tags: [dicke, general-k, ambient-subflat, triple-hub, leader-triple, full-support-promotion, 4-cells]
uses: [S0620, S2940, S3002, S3025, S3623, S3626, S3844]
related: [S0622, S2107, S3103, S3105, S3625, S4323]
proofs: [attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md]
superseded_by: S4323
statement_sha: 9f55170fb89d22dd
---

## Statement

Fix an auxiliary triple-flat dimension cutoff $d_3^* \ge T_*^{(4)} + 2$. Partition all surviving deep 4-cells $T \in \binom{H_{\mathrm{deep}}}{4}$ into:
- **Low-triple 4-cells ($\mathcal{T}_4^{\mathrm{low}\text{-}3}$):** there exists at least one subtriple $S \in \binom{T}{3}$ with $\dim A_S \le d_3^*$;
- **High-triple jump 4-cells ($\mathcal{T}_4^{\mathrm{jump}}$):** every subtriple $S \in \binom{T}{3}$ satisfies $\dim A_S > d_3^*$, while $\dim A_T \le T_*^{(4)} + 2$.

Then:
1. **(Complete absorption of all surviving 3-cells and all low-triple 4-cells into $\le \binom{M}{3}$ flats of dimension $\le d_3^*$):**
   Every surviving 3-cell $\Omega_S^\circ$ ($\dim A_S \le T_*^{(3)} + 1 \le d_3^*$) and every low-triple 4-cell $\Omega_T^\circ$ ($T \in \mathcal{T}_4^{\mathrm{low}\text{-}3}$) satisfies $\Omega_T^\circ \subseteq A_T \subseteq A_S$ for some $S \in \binom{H_{\mathrm{deep}}}{3}$ with $\dim A_S \le d_3^*$. Thus the union of all surviving 3-cells and all low-triple 4-cells is covered by at most $\binom{M}{3}$ intersection 3-flats $A_S$ of dimension $\le d_3^*$, with total weight-$k$ Dicke capacity at most $\binom{M}{3} D_k(d_3^*) \le \binom{M}{3}\binom{d_3^*}{k}$.
2. **(Triple-hub full-support promotion and relative codimension jump for $\mathcal{T}_4^{\mathrm{jump}}$):**
   For any $T = S \cup \{l_4\} \in \mathcal{T}_4^{\mathrm{jump}}$ and any active triple parity $b = a|_S \in W_S^{\mathrm{act}}$, the ambient triple subflat $F_0 := A_{S,b}$ has dimension $\dim F_0 \ge \dim A_S - 2 \ge d_3^* - 1 > T_*^{(3)}$, while $E_{l_4} := F_0 \cap A_{l_4}$ has dimension $\le \dim A_{1234} \le T_*^{(4)} + 2$, forcing a relative codimension jump
   $$c(l_4 | F_0) := \dim F_0 - \dim(F_0 \cap A_{l_4}) \ge d_3^* - T_*^{(4)} - 3.$$
   Whenever $F_0 \cap A_{l_4}$ has one parity sector $a_4 \in \mathbb{F}_2$ of dimension $> T_*^{(4)}$ and the complementary sector $1 - a_4$ of dimension $\le T_*^{(4)}$, promoting the $a_4$-sector correction from $A_{T,(b,a_4)}$ to $F_0 \cap A_{l_4}$ (or to $F_0 = A_{S,b}$) disengages the high sector without adding any low-dimensional flat outside $F_0 \cap A_{l_4}$.

## Proof Summary

Part (1) follows from $\Omega_T^\circ \subseteq A_T \subseteq A_S$ (`S2947(2)`) together with the single-flat dimension bound $\dim A_{123} \le T_*^{(3)} + 1 \le d_3^*$ for all surviving 3-cells (`S3266(1)`) and the Dicke flat intersection bound $D_k(d_3^*) \le \binom{d_3^*}{k}$ (`S0620`). Part (2) follows from $\dim A_{S,b} \ge \dim A_S - 2$ and $\dim(F_0 \cap A_{l_4}) \le \dim A_{1234} \le T_*^{(4)} + 2$ (`S3266(2)`), lifting `S3002` and `S3025` from pair hubs to triple hubs. See Theorem 6.1 of `attacks/round32-krypton/01-ambient-subflat-zero-crosstalk-4cells-k7.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 01, Agent 01): verdict Gap: (1) correct; (2) "in exact analogy with S3002/S3025"
- 2026-10-30 attacks/round35-repair/succ-01-report.md: stays stated; clause 1 is inside S3625, and clause 2's promotion sentence has no proof and its cap needs S3626.
- 2026-10-30 attacks/round35-repair/W2-D-report.md: S2947 re-pointed to S3844, since S3267 needs $\Omega_T^\circ\subseteq A_S$.
- 2026-10-31 attacks/round38-prove/P01-report.md: $D_k(d)\le\binom dk$ is false for the $D_k$ of S0041; clause 1 is inside S3625; non-empty sectors have equal dimension, so the promotion sentence is empty; S4323 holds clause 2.
- 2026-10-31 Referee `attacks/round38-prove/referee-Q02.md` confirmed the rejection of the sealed text.
