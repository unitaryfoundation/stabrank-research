---
id: S2625
aliases: [S2625]
kind: theorem
title: Low-dimension intersection cell counting via component disjointness and codimension drop at fixed k in {3,4,5,7}
status: deprecated
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S0425, S2240, S2342, S2620, S4061, S4062, S4080, S4091, S0183, S2400, S4115]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2150, S2405, S4116]
proofs: [attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
superseded_by: S4116
tags: [dicke, low-dimension-cells, component-disjointness, codimension-drop, fixed-k, super-quadratic, round31]
statement_sha: 38f5027a2f5899a8
---

## Statement

In the setting of [[S2624]] at $e_{\mathrm{sh}} = 0$ (so $H_{\mathrm{deep}} = \{l \in H : v_\varpi(c_l) \le -1\}$ and $H_{\ge 3} = \{l \in H : -v_\varpi(c_l) \ge 3\}$) with $\varpi^3$-normalized pieces ([[S2342]]):
1. **(Structural Pruning of Active 3-Cells in $H_{\ge 3}$):**
   For any 3-tuple $T = \{l_1, l_2, l_3\} \in \binom{H_{\ge 3}}{3}$ ($e_1 \ge e_2 \ge e_3 \ge 3$), the local replacement $\tilde{f}_T$ in [[S2624]](2) can be chosen identically zero ($\tilde{f}_T \equiv 0$) unless **all** of the following hold:
   - **(a) Strict $2+1$ Valuation Profile:** $e_1 = e_2 > e_3 \ge 3$ ([[S2344]](3));
   - **(b) Distinct Active 2-Cell Components and Valuation Locking when $e_1 \ge e_3 + 3$:** If $e_1 = e_2 \ge e_3 + 3$, then $v_\varpi(c_{l_1} - c_{l_2}) = -e_3 \le -3 < 0$, so $l_1$ and $l_2$ must belong to **distinct connected components** $\mathcal{K}(l_1) \ne \mathcal{K}(l_2)$ of $\Gamma_2^{\mathrm{deep}}$ ([[S2342]](3)), and $e_3 = -v_\varpi(c_{r_{\mathcal{K}(l_1)}} - c_{r_{\mathcal{K}(l_2)}})$ is uniquely determined by $(\mathcal{K}(l_1), \mathcal{K}(l_2))$;
   - **(c) Dense-Cell Integrality Extension for High-Dimension 3-Intersections:** If $\dim A_{123} > d_{\mathrm{cut}}(3) = T_*(\mu_0) + 6 + \lceil \log_2 M \rceil + 2$ (where proper flat-closed supersets in $H_{\ge 3}$ have dimension $\le T_*(\mu_0)$), then by [[S2620]] and [[S2421]], $r_T^{\mathrm{deep}}(x) \in \varpi^{-2} R$ holds on **100% of $A_{123}$**, so $\tilde{f}_T = r_T^{\mathrm{deep}}|_{A_{123}}$ has unpunctured single-flat depth $\le 4$ ([[S0425]]) and $\dim A_{123} > T_*(\mu_0)$, contributing **zero** to $\mathcal{F}_{\mathrm{lo}}^{\max}$.
2. **(Spanning-Tree Codimension Drop Exclusion of Low-Dimension $m$-Cells):**
   Every $A_S \in \mathcal{F}_{\mathrm{lo}}^{\max}(H_{\ge 3}, [3, \mu_0], T_*(\mu_0))$ must satisfy, for **every** directed spanning tree $\mathcal{T}$ on $S$ rooted at $l_1 \in S$:
   $$\sum_{(u,v) \in E(\mathcal{T})} \mathrm{codim}_{A_u}(A_u \cap A_v) \ge \dim A_{l_1} - T_*(\mu_0), \qquad \sum_{l \in S} (n - \dim A_l) \ge n - T_*(\mu_0).$$
   In particular, no tuple $S$ connected in the low-codimension overlap graph $G_{\le \Delta}$ rooted at a piece with $\dim A_{l_1} > T_*(\mu_0) + (|S|-1)\Delta$ can belong to $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\ge 3}, [3, \mu_0], T_*(\mu_0))$ ([[S2345]](3)).
3. **(Explicit Fixed-$k$ Rank Lower Bounds for $k \in \{3, 4, 5, 7\}$):**
   Under [[S2624]](2) at $e_{\mathrm{sh}} = 0$, if $h_{\operatorname{Ov}_{\mu_0+1}(H_{\mathrm{deep}}) \setminus U_{\le T_*(\mu_0)}}(k) \le (1 - \delta)\binom{n}{k}$ ($\delta \in (0, 1]$), then:
   - at $\mu_0 = 2$ for every $k \in \{3, 4, 5, 7\}$, $\chi(D^n_k) \ge \delta \binom{n}{k} / D_k(a_N - 1 + \lceil 5k/2 \rceil) = \Omega_{k,\delta}((n/\log n)^k)$ ([[S2346]]);
   - at $\mu_0 = 3$ for $k = 7$, $\chi(D^n_7) = \Omega_\delta((n/\log n)^{7/3}) = \omega(n^{2.33})$ unconditionally; and for $k \in \{3, 4, 5\}$, $M + N_3^{\mathrm{lo}} = \Omega_{k,\delta}((n/\log n)^k)$ where $N_3^{\mathrm{lo}} := |\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\ge 3}, [3, 3], T_*(3))|$, giving $\chi(D^n_k) \ge n^{2+\epsilon}$ whenever $N_3^{\mathrm{lo}} = O(M^{k/(2+\epsilon)})$.

## Description

Analyzes the surviving low-dimension intersection flats $\mathcal{F}_{\mathrm{lo}}^{\max}(H_{\ge 3}, [3, \mu_0], T_*(\mu_0))$ in the pair-eliminated slicing bound of [[S2624]] at fixed $k \in \{3, 4, 5, 7\}$, combining active-2-cell component disjointness ([[S2342]], [[S2403]]), dense-cell Reed–Muller integrality extension ([[S2421]], [[S2620]]), and spanning-tree codimension drop ([[S2345]]).

## Evidence

Proved in `attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md` (Section 5, Theorem 5.2).

## History

- 2026-10-22 created in round 31 Wave 2 by Agent 17.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: $d_{\mathrm{cut}}(3)$ in (1c) is the recursion, S4031. S2344(3) profile and the gap $\ge3$ lock in (1a),(1b) are S2401(1),(2), already in uses.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: clause 2 uses the spanning-tree drop, S4061. Clause 3 at $\mu_0=2$ is S4062; its rate $(n/\log n)^k$ was already the correct one.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N05.md`): Overclaimed. Clause 3 at $k\in\{3,4,5\}$ rests on the $H_{\ge3}$ form of S2624(2). Clauses 1, 2, $\mu_0=2$ and $k=7$ stand. |
- 2026-10-30 attacks/round36-referee/Z1-report.md: (1a), (1b) use S2401(1), (2), which stand as S4080(1), (2).
- 2026-10-30 attacks/round36-referee/Z2-report.md: (1c) uses S2421(2), kept in S4091; depth $\le4$ is in $L_S(V_T)$ by S4091(3a), and on $A_{123}$ S4091(3b) gives $\le5$. S2420 never invoked.
- 2026-10-30 attacks/round36-referee/Z4-report.md: Overclaimed in attacks/round36-referee/referee-N05.md; clause 3 at $k\in\{3,4,5\}$ needs the $H_{\ge3}$ form of S2624(2). Corrected in S4116 with $N_3^{lo}$ over $H_{deep}$.
