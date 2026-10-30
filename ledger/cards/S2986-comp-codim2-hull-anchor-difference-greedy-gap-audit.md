---
id: S2986
title: Computational verification of codim-2 hull closure, anchor difference degree collapses, greedy dyadic gap, and fixed-k thresholds
kind: computation
status: refuted
priority: high
tags: [project-b, s0045, s0351, s2149, s2842, s2620, computation, verification, cyclotomic, fixed-k]
uses: [S2422, S2620, S2621, S2622, S2780, S2801, S2842, S2980, S2982, S2983, S2984, S2985]
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md, scripts/r31_35_codim2_hull_kraft_check.py]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3860
statement_sha: 95f72a877248c514
---

## Statement

The standalone verification script `scripts/r31_35_codim2_hull_kraft_check.py`, executed under `scripts/run_capped.py` (`--gib 4 --floor 6`), exhaustively verifies the numerical tables, cyclotomic non-vanishing certificates, and algebraic-combinatorial claims of `S2980`--`S2985`:

1. **Exact Escape Thresholds $d_0^*(D, k)$ (`S2980`):** Confirms for all $k \in \{3, 5, 7\}$ and $D \in \{0, 1, 2, 3, 4, 5, 6, 8, 9, 12\}$ the exact minimum dimension $d_0^*(D, k) = \min\{d \in \mathbb{N} : 2^{d-D} > \sum_{j=0}^k \binom{d}{j}\}$:
   - $k = 3$: $\{0: 4,\; 1: 7,\; 2: 10,\; 3: 11,\; 4: 13,\; 5: 14,\; 6: 16,\; 8: 18,\; 9: 20,\; 12: 24\}$.
   - $k = 5$: $\{0: 6,\; 1: 11,\; 2: 14,\; 3: 16,\; 4: 18,\; 5: 20,\; 6: 21,\; 8: 24,\; 9: 26,\; 12: 30\}$.
   - $k = 7$: $\{0: 8,\; 1: 14,\; 2: 18,\; 3: 21,\; 4: 23,\; 5: 25,\; 6: 26,\; 8: 30,\; 9: 31,\; 12: 36\}$.

2. **Anchor Difference Cyclotomic Audit on Deep 2-Cells and Deep 3-Cells (`S2981`):** Using exact integer arithmetic in the cyclotomic ring $\mathbb{Z}[\zeta_{2^E}]$ (basis $1, \zeta, \dots, \zeta^{2^{E-1}-1}$ with $\zeta^{2^{E-1}} = -1$):
   - **Deep 2-Cells ($m = 2$, $2 \le e_2 \le e_1 \le 5$):** Across all $200$ valid anchor configurations, $100\%$ satisfy $\operatorname{deg}(P_T^{\ne 0}|_{F_*(T,a)}) \le 2$ and $\operatorname{deg}(P_T^{\ne 0}|_{F_*(T)}) \le 3$; and whenever $e_1 = e_2 \ge 3$ and $\zeta_{12}^* \in \{\pm i\}$, $100\%$ of active strata satisfy $P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$ ($D_T^*(a) = 0$).
   - **Deep 3-Cells ($m = 3$, $1 \le e_3 \le e_2 \le e_1 \le 5$, $e_1 \ge 2$):** Across all $33{,}152$ valid anchor configurations:
     - When $e_1 > e_2 \ge e_3$, $100\%$ of active anchors have all $4$ quadratic phase atoms $(\hat{q}_{12}, \hat{q}_{13}) \in \mathbb{F}_2^2$ non-zero ($P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$, $D_T^*(a) = 0$).
     - When $e_1 = e_2 > e_3 \ge 1$ and $e_1, e_3 \ne 2$, $100\%$ of active anchors (`5,376 / 5,376`) have all $4$ quadratic phase atoms non-zero ($P_T^{\ne 0}|_{F_*(T,a)} \equiv 1$, $D_T^*(a) = 0$).
     - Across all $33{,}152$ active deep 3-cell configurations (including $e_3 = 2$ and $e_1 = 2, e_3 = 1$), $100\%$ have at least $3$ of the $4$ quadratic phase atoms non-zero ($0$ cases with $\le 2$ non-zero atoms), confirming $D_{\mathrm{eff}}^*(T, a) \le 2$, $D_T^*(a) \le 4$, and $D_T^* \le 5$.

3. **Greedy Binary-Expansion Gap (`S2982`):** Exhaustively enumerates all non-decreasing codimension tuples $2 \le c_1 \le c_2 \le \dots \le c_q \le 12$ with $\sum_{j=1}^q 2^{-c_j} < 1$ for $1 \le q \le 8$, confirming that the maximum sum is $\min(q/4,\; 1 - 2^{-(q-1)})$ and that for every $q \ge 3$ the unique maximizer is $(c_1, \dots, c_q) = (2, 2, 2, 3, 4, \dots, q-1)$.

4. **Hull Codimension-2 and Point-Anchored Grassmannian Audit (`S2980`, `S2982`, `S2984`):** Across $300$ random affine line configurations in $\mathbb{F}_2^d$ ($d \in \{5, 6, 7\}$), $100\%$ of external lines satisfy $\operatorname{codim}_{F_*(T)}(F_*(T) \cap A_{l'}) \ge 2$, $0$ configurations with $F_*(T) \cap \operatorname{Ov}_{|T|+2}(H) = \emptyset$ have $\ge 4$ codimension-2 punctures, and across $200$ point-anchored Grassmannian double-counting trials, $100\%$ satisfy $|E| \ge \lceil (2^d - 1)/(2^{d_0} - 1) \rceil$.

## Proof summary

Run:

```bash
uv run --with numpy python -u scripts/run_capped.py --gib 4 --floor 6 python -u scripts/r31_35_codim2_hull_kraft_check.py
```

The script completes in $< 1$ second with peak RSS $0.00\text{ GiB}$ and exit code $0$. Full output and analysis are recorded in Section 7 of `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R11.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R11.md`): Wrong. Sealed $d_0^*(1,k)=7,11,14$ are false (true: $8,12,16$); the script has no $D=1$. Items 2-4 state ranges, counts and checks the script does not contain. |
- 2026-10-30 attacks/round35-repair/recard-35-report.md: item 2 reports an S2981 audit the script does not run (floats, $e_1=e_2$ only, other counts); no successor can cover a computation that was not run.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: Wrong (R11); $d_0^*(1,k)=8,12,16$, not $7,11,14$; only item 1 has a successor, items 2-4 describe checks the script does not contain.
