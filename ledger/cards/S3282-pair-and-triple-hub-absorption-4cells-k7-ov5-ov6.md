---
id: S3282
kind: theorem
status: deprecated
referees: []
title: Pair-Hub (A12 -> Ov5) and Triple-Hub (A123 -> Ov6) Absorption of 4-Cells at k = 7
tags:
  - dicke-state
  - stabilizer-rank
  - hub-absorption
  - overlap-4
  - overlap-5
  - k7
uses:
  - S2140
  - S3004
  - S3020
  - S3025
  - S3026
  - S3280
  - S3281
proofs: [attacks/round32-krypton/02-hub-absorption-on-k7-pruned-ov4.md]
superseded_by: S3025
statement_sha: ec0c335b243434ef
---

# S3282: Pair-Hub ($A_{12} \to \operatorname{Ov}_5$) and Triple-Hub ($A_{123} \to \operatorname{Ov}_6$) Absorption of 4-Cells at $k = 7$

## Statement

Let $k \in \{5, 7\}$, $e_{\mathrm{sh}} \ge 0$, $T_*^{(4)} = a_N + 21 + e_{\mathrm{sh}} + 4 = O(\log n)$, and $T_*^{\mathrm{sub}} = T_*^{(4)} + 3 = O(\log n)$. Let $\mathcal{P}_{\mathrm{hub}}$ denote the family of core-regular deep pair flats $A_{12} = A_{l_1} \cap A_{l_2}$ ($|\mathcal{P}_{\mathrm{hub}}| \le \binom{M}{2}$), and let $\mathcal{T}_{\mathrm{hub}}$ denote the family of core-regular high-dimension deep triple flats $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$ with $\dim A_{123} > d_3^* \ge T_*^{\mathrm{sub}}$ ($|\mathcal{T}_{\mathrm{hub}}| \le \binom{M}{3}$). Then:

1. **Direct Pair-Hub Absorption ($A_{12} \to \operatorname{Ov}_5$) on $\mathcal{P}_{\mathrm{hub}}$**:
   On every hub-regular pair flat $A_{12} \in \mathcal{P}_{\mathrm{hub}}$ ($s = |F_{\mathrm{full}}^{\mathrm{deep}}(A_{12})| \ge 2$), the spanning-tree hub exchange (`S3025(1)`) combined with `S3280` and `S3281` eliminates the full-support base, **all** 3-cells, and **all** 4-cells (both ambient-high and ambient-low) on $A_{12} \setminus (U_{\le T_*}(A_{12}) \cup \operatorname{Ov}_5(H_{\mathrm{deep}}))$ at zero cost, while absorbing $U_{\le T_*}(A_{12})$ costs at most $(M-2) D_k(T_*)$ per pair and at most
   $$\sum_{A_{12} \in \mathcal{P}_{\mathrm{hub}}} (M-2) D_k(T_*) \le \binom{M}{2}(M-2) D_k(T_*) = O\bigl(M^3 (\log n)^{(k-1)/2}\bigr)$$
   across all hub-regular pairs.

2. **Direct Triple-Hub Absorption ($A_{123} \to \operatorname{Ov}_6$) on $\mathcal{T}_{\mathrm{hub}}$**:
   On every hub-regular high triple flat $A_{123} \in \mathcal{T}_{\mathrm{hub}}$ ($s = |F_{\mathrm{full}}^{\mathrm{deep}}(A_{123})| \ge 3$):
   - Every surviving ambient-low 4-cell slice ($\dim A_{Q, a} \le T_*^{(4)}$) on $A_{123}$ is promoted into $U_{\le T_*^{\mathrm{sub}}}(A_{123})$ by `S3281(2)`;
   - Every ambient-high 4-cell slice ($\dim A_{Q, a} > T_*^{(4)}$) and every high-dimension 5-cell ($\mu = s + 2 = 5$) on $A_{123} \setminus (U_{\le T_*^{\mathrm{sub}}}(A_{123}) \cup \operatorname{Ov}_6(H_{\mathrm{deep}}))$ is eliminated at zero weight-$k$ closure cost by `S3280` and `S3025(2)`.
   Thus absorbing $U_{\le T_*^{\mathrm{sub}}}(A_{123})$ eliminates **all** 4-cells and **all** high-dimension 5-cells on $A_{123}$, jumping directly to $\operatorname{Ov}_6(H_{\mathrm{deep}})$ at weight-$k$ cost $\le (M-3) D_k(T_*^{\mathrm{sub}})$ per triple hub.

## Proof Sketch

Combines `S3025(1)-(2)` at depths $s = 2$ and $s = 3$ with `S3280` (ambient-high zero-crosstalk elimination) and `S3281(2)` (promotion of ambient-low 4-cells into $U_{\le T_*^{\mathrm{sub}}}(A_{123})$). See Theorem 3.1 of `attacks/round32-krypton/02-hub-absorption-on-k7-pruned-ov4.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 02 and 03, Agents 02 and 03): verdict Gap: restates S3025 at a different threshold; "core-regular" (S2888) not in uses; cost exponent false
- 2026-10-30 attacks/round35-repair/succ-0203-report.md: (1),(2) restate S3025(1),(2) at another threshold, core-regular is undefined here, and the cost is false.
