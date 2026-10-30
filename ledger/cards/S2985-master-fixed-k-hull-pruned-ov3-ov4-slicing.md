---
id: S2985
title: Master fixed-k hull-pruned Ov3 and Ov4 slicing theorem for k in 3, 5, 7
kind: theorem
status: refuted
priority: high
tags: [project-b, s0045, s0351, s2149, s2842, s2620, ov3, ov4, fixed-k, slicing]
uses: [S0001, S0004, S0041, S0047, S0052, S0065, S0420, S0425, S0623, S2100, S2101, S2102, S2140, S2142, S2240, S2241, S2242, S2341, S2342, S2343, S2344, S2345, S2346, S2400, S2401, S2402, S2420, S2421, S2422, S2480, S2483, S2484, S2486, S2620, S2621, S2622, S2623, S2624, S2780, S2784, S2800, S2801, S2802, S2805, S2824, S2825, S2842, S2906, S2980, S2982, S2983, S2984, S3760, S3764, S3765, S3768, S3770, S3772, S3773, S3775]
related: [S0023, S0045, S0351, S0622, S2107, S2108, S2149, S2986]
proofs: [attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md]
created: 2026-10-22
date: 2026-10-22
superseded_by: S3864
statement_sha: 478869ef91384f5f
---

## Statement

Fix $k \in \{3, 5, 7\}$ and let $H \subseteq \mathcal{L}$ be a $k$-dispersion-bounded active line family ($\operatorname{disp}(H) \le k$). Then across every active cell $T \subseteq H$ with $\Omega_T^\circ \ne \emptyset$:

1. **Exact Hull Escape Dimensions and Zero-Side-Condition Pruning:** On every active parity sub-hull $F_*(T, a) = \operatorname{aff}_{\mathbb{F}_2}(\Omega_{T,a}^\circ)$ ($\Omega_{T,a}^\circ \ne \emptyset$) of dimension $d_*(T, a) := \dim_{\mathbb{F}_2} F_*(T, a)$, no external line $l' \in (L \cup H) \setminus T$ can cut $F_*(T, a)$ in codimension $0$ or $1$ ($\operatorname{codim}_{F_*(T,a)}(F_*(T,a) \cap A_{l'}) \ge 2$), and escape into deeper overlap $(F_*(T,a) \cap U_{\le T_*}) \cup (F_*(T,a) \cap U_T^H) \ne \emptyset$ is forced unconditionally (for arbitrary $M = |H|$) as soon as $d_*(T, a) \ge d_0^*(D_{\mathrm{eff}}^*(T, a), k)$:
   - **Singletons ($|T| = 1$), Shallow Cells ($e_1 \le 1$), Balanced Deep 2-Cells ($e_1 = e_2 \ge 3$), and Balanced Deep 3-Cells ($e_1 = e_2 > e_3 \ge 1$, $e_1, e_3 \ne 2$, or $e_1 > e_2 \ge e_3$):** $D_{\mathrm{eff}}^*(T, a) = 0$, so escape holds for all
     $$
     d_*(T, a) \ge \begin{cases} 4 & (k=3), \\ 6 & (k=5), \\ 8 & (k=7). \end{cases}
     $$
   - **All Remaining Deep 2-Cells ($|T| = 2$, $e_1 \ge 2$) and Deep 3-Cells ($|T| = 3$, $e_1 \ge 2$):** $D_{\mathrm{eff}}^*(T, a) \le 2$, so escape holds for all
     $$
     d_*(T, a) \ge \begin{cases} 10 & (k=3), \\ 14 & (k=5), \\ 18 & (k=7). \end{cases}
     $$
   - **General $m$-Cells ($|T| = m \ge 4$):** $D_{\mathrm{eff}}^*(T, a) \le 2(m-1)$ on parity sub-hulls and $D_T^* \le 3m - 4$ on full hulls (`S2981`), with exact thresholds $d_0^*(D, k)$ given by `S2980`(4).

2. **Fixed-$k$ Slicing Under $\operatorname{Ov}_3(H) = \emptyset$ ($\mu_0 \le 2$):** If $\operatorname{Ov}_3(H)$ has been sliced away on an ambient subflat $W$, then every active 2-cell $T = \{l_1, l_2\} \subseteq H$ has $U_T^H = \emptyset$, so its parity sub-hulls $F_*(T, a) \subseteq W \cap A_T$ satisfy
   $$
   d_*(T, a) \le d_0^*(D_{\mathrm{eff}}^*(T, a), k) - 1 \le \begin{cases}
   3\text{ (if } D_{\mathrm{eff}}^*=0\text{) or } 9\text{ (general)}, & k = 3, \\
   5\text{ (if } D_{\mathrm{eff}}^*=0\text{) or } 13\text{ (general)}, & k = 5, \\
   7\text{ (if } D_{\mathrm{eff}}^*=0\text{) or } 17\text{ (general)}, & k = 7.
   \end{cases}
   $$
   Every singleton hull $F_*(\{l\})$ ($l \in H$) has $D_{\mathrm{eff}}^* = 0$ and pairwise-disjoint external punctures $F_*(\{l\}) \cap A_{l'}$ ($l' \in H \setminus \{l\}$) of codimension $\ge 2$, so at most $3$ external lines cut $F_*(\{l\})$ in codimension $2$, $\beta(F_*(\{l\})) = \mathcal{K}_H(F_*(\{l\})) \le 1 - 2^{-\min(q-1,\, c_{\max})}$, and whenever $d_*(\{l\}) \ge d_0^*(0, k) \in \{4, 6, 8\}$, $F_*(\{l\})$ is forced to meet $\operatorname{Ov}_2(H)$ in at least $\left\lceil (2^{d_*(\{l\})} - 1)/(2^{d_0^*(0,k)} - 1) \right\rceil$ points.

3. **Fixed-$k$ Slicing Under $\operatorname{Ov}_4(H) = \emptyset$ ($\mu_0 \le 3$):** If $\operatorname{Ov}_4(H)$ has been sliced away on $W$, then:
   - **(a) Terminal 3-Cell Hull Bound:** Every active 3-cell $T = \{l_1, l_2, l_3\} \subseteq H$ has $U_T^H = \emptyset$, so its parity sub-hulls satisfy $d_*(T, a) \le d_0^*(0, k) - 1 \in \{3, 5, 7\}$ across all degree-0 regimes of `S2981` and $d_*(T, a) \le d_0^*(2, k) - 1 \in \{9, 13, 17\}$ across the two exceptional depth regimes ($e_3 = 2$ and $e_1 = 2, e_3 = 1$).
   - **(b) Intermediate 2-Cell Hull Disjoint-Puncture Structure:** Every active 2-cell $T = \{l_1, l_2\} \subseteq H$ has $F_*(T, a) \cap \operatorname{Ov}_4(H) = \emptyset$, so all external punctures $l' \in \mathcal{I}_H^*(F_*(T, a))$ are pairwise disjoint inside $F_*(T, a)$ with $\operatorname{codim}_{F_*(T,a)}(F_*(T,a) \cap A_{l'}) \ge 2$, at most $3$ have codimension $2$, and $\beta(F_*(T, a)) = \mathcal{K}_H(F_*(T, a)) \le 1 - 2^{-\min(q-1,\, c_{\max})}$. Whenever $d_*(T, a) \ge d_0^*(D_{\mathrm{eff}}^*(T, a), k)$, $F_*(T, a)$ spawns at least $\left\lceil (2^{d_*(T,a)} - 1)/(2^{d_0^*} - 1) \right\rceil$ points of $\operatorname{Ov}_3(H)$ with a mandatory codimension drop $\dim F_*(T', a') \le d_*(T, a) - 2$.
   - **(c) Singleton Hull Multiplicity-2 Kraft Cap:** On every singleton hull $F_*(\{l\})$, each point of $U_{\{l\}}^H \cap F_*(\{l\})$ has external multiplicity $\mu \in \{1, 2\}$, so by `S2984`(2) at most $7$ external lines can cut $F_*(\{l\})$ in codimension $2$, and peeling at most $r \le 7$ point-anchored hyperplanes through $x_0 \in \Omega_{\{l\}}^\circ$ eliminates all codimension-2 punctures on $F_*(\{l\})$ while preserving $x_0$ and reducing dimension by at most $7$.

## Proof summary

Combine `S2980` (Hull Reed--Muller Sandwich and Point-Anchored Grassmannian Bound), `S2981` (Universal Anchor Difference Formula and degree collapses $D_{\mathrm{eff}}^*(T,a) \in \{0, 2\}$ on active deep 2-cells and 3-cells), `S2982` (Disjoint-Puncture Dyadic Denominator Law and Greedy Binary Gap at $|T| = \mu_0 - 1$), `S2983` (Double Codimension Drop and Downward Induction on $d_*(T)$), and `S2984` (Point-Anchored Hyperplane Peeling and $M$-free Multiplicity-Kraft cap $< \mu \cdot 2^c$).

Full details are given in Theorem 6.1 of `attacks/round31-argon/35-codim2-hull-kraft-ov4-pruning.md`.

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R11.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R11.md`): Wrong. Clauses 2, 3(a), 3(b) drop $U_{\le T_*}$ from the escape set; one high piece plus point pieces refutes them. Clause 1's $D_T^*\le3m-4$ is unproved for $m\ge4$. |
- 2026-10-30 attacks/round35-repair/recard-35-report.md: the clause $e_1>e_2$ is vacuous and needs no card; $3m-4$ comes only by S3775; own status governed by R11 Wrong.
- 2026-10-30 attacks/round35-repair/W2-E-report.md: Wrong; clause 1 is S3864; clauses 2, 3(a), 3(b) drop $U_{\le T_*}$ from the escape set and are false; repaired forms S3862, S3863, S3869 need $F\cap U_{\le T_*}=\emptyset$.
