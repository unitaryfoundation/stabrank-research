---
id: S3202
slug: deep-3cell-degree-3-and-2-collapse-on-hull-subflats
title: Universal Degree-3 and Degree-2 Non-Vanishing Collapse on Hull Subflats of Deep 3-Cells
kind: theorem
status: refuted
priority: high
tags: [round-31, wave-3, deep-3-cell, degree-collapse, layer-cell-hull, ov3-elimination, grassmannian-slicing]
uses: [S0001, S0004, S0052, S0065, S2240, S2422, S2760, S2782, S2783, S2801, S2841, S2842, S2905, S3200, S3201]
related: [S0045, S0622, S2149, S3203, S3204, S3205, S3206]
proofs: [attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md]
scripts: [scripts/r31_46_grassmannian_ov4_elimination_verify.py]
created: 2026-10-22
date: 2026-10-22
superseded_by: S4017
statement_sha: 6d9de13262281287
---

## Statement

Let $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ be a realized deep 3-cell ($\Omega_T^\circ = (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$) with ordered exponents $e_{l_1} \ge e_{l_2} \ge e_{l_3} \ge e_{\mathrm{sh}} + 1$. By `S2783(2)`, the top two exponents tie ($e_1 := e_{l_1} = e_{l_2}$), $e_3 := e_{l_3} < e_1$ with gap $\delta := e_1 - e_3 \ge 1$, and on the entire Layer-Cell Hull $F_*(T) = \mathrm{aff}_{\mathbb{F}_2}(\Omega_T^\circ)$ the shifted linear bit $\tilde{\lambda}_{12}(x) := \lambda_{l_1}(x) \oplus \lambda_{l_2}(x) \oplus \beta_{12} \oplus 1$ vanishes identically ($\tilde{\lambda}_{12}|_{F_*(T)} \equiv 0$, so $\tilde{r}_\lambda(T, F_*(T)) \le 1$).

Let $\tilde{\lambda}_{13}(x) := \lambda_{l_1}(x) \oplus \lambda_{l_3}(x) \oplus \beta_{13}$ be the remaining relative linear bit, and let $\tilde{q}_{12}(x), \tilde{q}_{13}(x)$ be the shifted quadratic bits on $F_*(T)$ such that $i^{a_2(x)}(-1)^{q_2(x)} = -i \cdot (-1)^{\tilde{q}_{12}(x)}$ and $i^{a_3(x)}(-1)^{q_3(x)} = i^{\tilde{\lambda}_{13}(x)}(-1)^{\tilde{q}_{13}(x)}$ relative to $l_1$. Define the degree-$\le 2$ polynomial on $F_*(T)$:
$$
\Phi_{123}(x) := \tilde{q}_{12}(x) \oplus \mathbf{1}_{\delta=1}\tilde{\lambda}_{13}(x) \oplus \mathbf{1}_{\delta \ge 3}.
$$

Then:
1. **(Modulo-$\varpi^{2\delta+3}$ Vanishing Outside $\Lambda_k$).** For every $x \in (F_*(T) \setminus U_{\le T_*}) \setminus \Lambda_k$, $\Phi_{123}(x) = 0$. That is, $\Phi_{123}(x) = 1 \implies g_T^H(x) \ne 0$ on $F_*(T) \setminus U_{\le T_*}$.
2. **(Universal Degree-3 / Degree-2 Dichotomy on Every Anchored Hull Subflat).** Let $F \subseteq F_*(T)$ be any affine subflat of dimension $d' = \dim_{\mathbb{F}_2} F$ containing at least one anchor $x_0 \in \Omega_T^\circ$.
   - **Branch A ($\Phi_{123}|_F \not\equiv 0$):** $\Phi_{123}|_F$ is a non-zero polynomial on $F$ of algebraic degree $b_{\mathrm{eff}}(T, F) := \deg_{\mathbb{F}_2}(\Phi_{123}|_F) \in \{1, 2\}$, and every $x \in \mathrm{supp}_F(\Phi_{123})$ satisfies $P_T^{\ne 0}(x) = 1$, so
     $$
     |\mathrm{supp}_F(P_T^{\ne 0})| \;\ge\; |\mathrm{supp}_F(\Phi_{123})| \;\ge\; 2^{d' - 2}.
     $$
   - **Branch B ($\Phi_{123}|_F \equiv 0$):** On $F$, the quadratic bit $\tilde{q}_{12}|_F$ collapses to the affine-linear function $\tilde{q}_{12}|_F \equiv \mathbf{1}_{\delta=1}\tilde{\lambda}_{13}|_F \oplus \mathbf{1}_{\delta \ge 3}$. Substituting this identity into the exact $\mathbb{F}_2$-expansion of $P_T^{\ne 0}|_F$ eliminates $\tilde{q}_{12}|_F$:
     - If $\delta = 1$, $P_T^{\ne 0}|_F = 1 \oplus (1 \oplus \tilde{\lambda}_{13}|_F)(1 \oplus \tilde{q}_{13}|_F)$, which is a non-zero polynomial on $F$ (since $P_T^{\ne 0}(x_0) = 1$) of algebraic degree
       $$
       b_{\mathrm{eff}}(T, F) = \deg_{\mathbb{F}_2}(P_T^{\ne 0}|_F) \;\le\; 1 + 2 = 3, \qquad |\mathrm{supp}_F(P_T^{\ne 0})| \;\ge\; 2^{d' - 3}.
       $$
       (Moreover, if $\tilde{\lambda}_{13}|_F$ is constant on $F$, then $b_{\mathrm{eff}}(T, F) \le 2$ and $|\mathrm{supp}_F(P_T^{\ne 0})| \ge 2^{d' - 2}$.)
     - If $\delta \ge 2$, the pair sum $l_1 + l_2$ has exact 2-adic valuation $e_3 + 1 \ne e_3$, so $g_T^H(x)$ can never vanish at valuation $e_3$, and $P_T^{\ne 0}(x) \equiv 1$ for all $x \in F$, giving $b_{\mathrm{eff}}(T, F) = 0$ on Branch B; thus across both branches for $\delta \ge 2$,
       $$
       b^*(T, F) \;\le\; 2 \quad (\delta \ge 2), \qquad |\mathrm{supp}_F(P_T^{\ne 0})| \;\ge\; 2^{d' - 2}.
       $$
3. **(Exact Deep 3-Cell Degree Exponent $b_{\mathrm{deep}}^*(3)$ and Slicing Thresholds).** Across all subflats $F \subseteq F_*(T)$ with $F \cap \Omega_T^\circ \ne \emptyset$, the effective non-vanishing degree exponent of a deep 3-cell $T \in \binom{H_{\mathrm{deep}}}{3}$ is at most
   $$
   b_{\mathrm{deep}}^*(T) = \begin{cases}
   3, & \delta = e_1 - e_3 = 1, \\
   2, & \delta = e_1 - e_3 \ge 2.
   \end{cases}
   $$
   Consequently:
   - On any singleton-pinned subflat $E \subseteq F_*(T)$ containing $x_0$ ($E \in \{E_*^{(0)}(x_0), Q_{\mathrm{swap}}(x_0), F_{\mathrm{sun}}^{\mathrm{even}}(x_0)\}$), the $k$-independent point-indicator slicing threshold of `S3200` drops from $d_0^*(3) = 7$ (`S2783`) down to
     $$
     d_{0,\mathrm{deep}}^*(T) = \begin{cases}
     4, & \delta = 1, \\
     3, & \delta \ge 2.
     \end{cases}
     $$
   - On $F_*(T)$ itself, the general $k$-dependent threshold $d_{\mathrm{tr}}^*(k; b_{\mathrm{deep}}^*(T))$ drops from $k + 4$ (`S2783` at $b^*=6$) down to
     $$
     d_{\mathrm{tr}}^*(k; b_{\mathrm{deep}}^*(T)) = \begin{cases}
     k + 3, & \delta = 1 \;\; (6, 8, 10 \text{ for } k = 3, 5, 7), \\
     k + 2, & \delta \ge 2 \;\; (5, 7, 9 \text{ for } k = 3, 5, 7).
     \end{cases}
     $$

## Proof

See Section 3 (Theorem 3.1) of `attacks/round31-argon/46-point-anchored-grassmannian-ov4-elimination.md`. Verified exhaustively across all $2^4 = 16$ bit configurations and all $64$ affine parameterizations in `scripts/r31_46_grassmannian_ov4_elimination_verify.py` (Suite 3).

## Evidence

Refuted in round 35: the counterexample is in `attacks/round35-repair/referee-R19.md`, under this card.

## History

- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R19.md`): Wrong. $\delta = 2$ Branch B: $P \equiv 1$ is false ($T$ = 1/4, 1/4, $-\frac12(-1)^Q$, $P = Q$). $\delta = 1$ formula for $P\vert_F$ false. Thresholds $k+3$, $k+2$ contradict route and E1. Route degree bound
- 2026-10-30 attacks/round35-repair/W2-L-report.md: the sealed card rests on objects that exist nowhere, while route Thm 3.1 is sound in the $C_T^H$ setting; successors S4017, S4018.
