---
id: S3283
kind: theorem
status: deprecated
referees: []
title: Two-Level Pair-to-Triple Stepping-Stone Cascade (A12 -> A123 -> Fr -> Ov5 / Ov6)
tags:
  - dicke-state
  - stabilizer-rank
  - stepping-stone
  - hub-absorption
  - overlap-5
  - k7
uses:
  - S2140
  - S3020
  - S3022
  - S3024
  - S3025
  - S3281
  - S3282
proofs: [attacks/round32-krypton/02-hub-absorption-on-k7-pruned-ov4.md]
superseded_by: S4320
statement_sha: 9e919c19d41736e0
---

# S3283: Two-Level Pair-to-Triple Stepping-Stone Cascade ($A_{12} \to A_{123} \to F_r \to \operatorname{Ov}_5 / \operatorname{Ov}_6$)

## Statement

Let $k \in \{5, 7\}$, $e_{\mathrm{sh}} \ge 0$, $T_*^{\mathrm{sub}} = T_*^{(4)} + 3 = a_N + 24 + e_{\mathrm{sh}} + 4 = O(\log n)$, and let $\Delta d := 6 + \lceil \log_2 M \rceil = O(\log n)$ be the universal per-step incremental threshold from `S3024`. Set $d_s^* := T_*^{\mathrm{sub}} + (5 - s)\Delta d$ for $s \in \{2, 3, 4, 5\}$ (so $d_2^* = T_*^{\mathrm{sub}} + 3\Delta d = O(\log n)$). Then for every deep pair flat $A_{12} = A_{l_1} \cap A_{l_2}$:

1. **Low Pair / Pair-Hub Dichotomy ($s = 2$)**:
   Either $\dim A_{12} \le d_2^*$ (absorbed into the low-pair union at cost $\le D_k(d_2^*)$), or $\dim A_{12} > d_2^*$ and $A_{12} \in \mathcal{P}_{\mathrm{hub}}$ (in which case `S3282(1)` absorbs all 3-cells and 4-cells on $A_{12}$ into $\operatorname{Ov}_5(H_{\mathrm{deep}})$ at cost $\le (M-2) D_k(d_2^*)$), or $\dim A_{12} > d_2^*$ and $A_{12} \notin \mathcal{P}_{\mathrm{hub}}$.

2. **Stepping-Stone Descent from Non-Hub Pair to High Triple ($s = 2 \to 3$)**:
   Whenever $\dim A_{12} > d_2^*$ and $A_{12} \notin \mathcal{P}_{\mathrm{hub}}$, `S3020(2)` and `S3022(2)` produce a phantom witness $l'_3 \in F_{\mathrm{prop}}^{\mathrm{deep}}(A_{12}) \setminus L_{d_3^*}(A_{12})$ such that $F_1 := A_{12} \cap A_{l'_3}$ is a high-dimension triple flat satisfying
   $$|F_{\mathrm{full}}^{\mathrm{deep}}(F_1)| \ge 3, \qquad \operatorname{codim}_{A_{12}}(F_1) \le 4 + \lceil \log_2 M \rceil \le \Delta d, \qquad \dim F_1 > d_3^*.$$
   If $F_1 \in \mathcal{T}_{\mathrm{hub}}$ is core-regular, `S3282(2)` absorbs all 4-cells and 5-cells on $F_1$ into $\operatorname{Ov}_6(H_{\mathrm{deep}})$ at cost $\le (M-3) D_k(T_*^{\mathrm{sub}})$.

3. **Bounded-Depth Termination in $\le 3$ Steps ($s = 2 \to 3 \to 4 \to 5$)**:
   Iterating `S3022(2)` and `S3024` at most twice more produces a chain $A_{12} = F_0 \supsetneq F_1 \supsetneq \dots \supsetneq F_r$ ($1 \le r \le 3$) with $s_j = |F_{\mathrm{full}}^{\mathrm{deep}}(F_j)| \ge 2 + j$ and $\dim F_j > d_{2+j}^* \ge T_*^{\mathrm{sub}}$ such that either $F_r$ ($r \in \{1, 2\}$) is a core-regular hub of depth $s_r \in \{3, 4\}$ absorbing all cells of overlap $\le s_r + 2 \in \{5, 6\}$ into $U_{\le T_*^{\mathrm{sub}}}(F_r) \cup \operatorname{Ov}_6(H_{\mathrm{deep}})$, or $r = 3$ and $s_3 \ge 5$, so $F_3 \subseteq \operatorname{Ov}_5(H_{\mathrm{deep}})$ directly.

## Proof Sketch

Combines `S3020(2)`, `S3022(2)`, `S3024` (non-accumulating base threshold $a_N + 21 + e_{\mathrm{sh}}$ across stepping-stone steps), and `S3282`. Since $s_j \ge 2 + j$, at most $3$ steps are required to reach $s_3 \ge 5$ ($\operatorname{Ov}_5(H_{\mathrm{deep}})$). See Theorem 4.1 of `attacks/round32-krypton/02-hub-absorption-on-k7-pruned-ov4.md`.

## History

- 2026-10-29 status set to `stated` (proof withdrawn) after the round-32 referee review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Routes 02 and 03, Agents 02 and 03): verdict Gap: per-step codimension bound holds only at $s=2$; non-accumulation needs a hypothesis false on non-hub flats
- 2026-10-30 attacks/round35-repair/succ-0203-report.md: (2) is S3025(3)(b), (3) fails past $s=2$, and the card has no use.
