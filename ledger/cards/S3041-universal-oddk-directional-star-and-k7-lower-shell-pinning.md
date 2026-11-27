---
id: S3041
aliases: [S3041]
kind: theorem
title: "Universal odd-k directional star reconstruction, origin-free k = 7 lower-shell pinning, and unconditional free-cone puncture bounds"
status: refereed
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
author: round31-argon-38
uses: [S0047, S2241, S2560, S2562, S2724, S2740, S2741, S4130]
related: [S0023, S0351, S0622, S2149, S3042, S3043, S3044, S3045]
proofs: [attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md]
tags: [Dicke, z4-quadratic-phase, directional-star, origin-free-pinning, layer-3, layer-5, layer-7, round31]
referees: [attacks/round35-repair/referee-R13.md]
statement_sha: a21a9da43174778f
---

## Statement

Let $s_0 \ge k + 1 \ge 4$ and let $q : \mathbb{F}_2^{s_0} \to \mathbb{Z}_4$ be any $\mathbb{Z}_4$-quadratic form $q(y) \equiv c_0 + \sum_{r=1}^{s_0} a_r y_r + 2 \sum_{1 \le r < s \le s_0} b_{rs} y_r y_s \pmod 4$.

1. **(Universal Odd-$k$ Directional Derivative Reconstruction and 3-Term Star Pinning):** For every odd integer $k \ge 1$ ($k \in \{1, 3, 5, 7, \dots\}$), every $k$-subset $S \in \binom{[s_0]}{k}$, and every coordinate $i_* \in [s_0] \setminus S$,
   $$q(\mathbf{1}_S) \equiv q(\mathbf{1}_S + e_{i_*}) - k \sum_{r \in S} \big(q(e_r + e_{i_*}) - q(e_r)\big) \pmod 4.$$
   Consequently, on the $(2k + 1)$-point outside-layer directional star stencil
   $$\mathcal{D}(S, i_*) := \big\{e_r : r \in S\big\} \cup \big\{e_r + e_{i_*} : r \in S\big\} \cup \big\{\mathbf{1}_S + e_{i_*}\big\} \subseteq \Lambda_1 \cup \Lambda_2 \cup \Lambda_{k+1} \subseteq \mathbb{F}_2^{s_0} \setminus \Lambda_k,$$
   for any $m \in \{1, 2, 3\}$ and any linear combination $g(y) = \sum_{j=1}^m c_j \tau_j(y)$ ($c_j \in \mathbb{C}$) of $\mathbb{Z}_4$-quadratic phases $\tau_j(y) = i^{q_j(y)}$, if $g(y) = 0$ for all $y \in \mathcal{D}(S, i_*)$ (with no hypothesis at $y = 0$), then $g(\mathbf{1}_S) = 0$.

2. **(Origin-Free $\Lambda_1 \cup \Lambda_2 \cup \Lambda_3$ Reconstruction and 35-Way Weight-3 Pinning at $k = 7$):** Let $k = 7$ and $S \in \binom{[s_0]}{7}$. For every 3-subset $S_3 \in \binom{S}{3}$,
   $$q(\mathbf{1}_S) + q(\mathbf{1}_{S_3}) \equiv -2 \sum_{r \in S_3} q(e_r) - \sum_{r \in S \setminus S_3} q(e_r) + 2 \sum_{\{r, s\} \in \binom{S_3}{2}} q(e_r + e_s) + \sum_{\{r, s\} \in \binom{S}{2} \setminus \binom{S_3}{2}} q(e_r + e_s) \pmod 4.$$
   For any $m \in \{1, 2, 3\}$ and $g(y) = \sum_{j=1}^m c_j \tau_j(y)$ on $Q_S \cong \mathbb{F}_2^7$, if $g(y) = 0$ on $Q_S \cap (\Lambda_1 \cup \Lambda_2)$ and $g(\mathbf{1}_S) \ne 0$, then $g(0) \ne 0$ and $g(\mathbf{1}_{S_3}) \ne 0$ for **all $35$** subsets $S_3 \in \binom{S}{3}$.

3. **(Unconditional Origin-Free Free-Cone Puncture Inequalities for 1-, 2-, and 3-Cells at $k = 3, 5, 7$):** In the setting of [[S2742]], let $T \subseteq H$ have size $|T| \in \{1, 2, 3\}$ with $0 \in A_T$ and $s_0 = s_0(A_T) \ge k + 1$, and let $W_w^{\mathrm{ext}}(A_T) := \big|(\mathcal{Q}_0(A_T) \cap \Lambda_w) \cap (U_{\le T_*} \cup U_T^H)\big|$. Then unconditionally (even when $0 \in U_{\le T_*} \cup U_T^H$, i.e. $T \subsetneq H^{(0)}$ or $0 \in U_{\le T_*}$):
   - **For every odd $k \ge 3$ ($k \in \{3, 5, 7, \dots\}$):**
     $$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k^{\mathrm{cone}}(A_T)\big| \le W_1^{\mathrm{ext}}(A_T) \binom{s_0 - 1}{k - 1} + \frac{2}{k - 1} W_2^{\mathrm{ext}}(A_T) \binom{s_0 - 2}{k - 2} + \frac{k + 1}{s_0 - k} W_{k+1}^{\mathrm{ext}}(A_T).$$
     In particular, at $k = 3$:
     $$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_3^{\mathrm{cone}}(A_T)\big| \le W_1^{\mathrm{ext}}(A_T) \binom{s_0 - 1}{2} + W_2^{\mathrm{ext}}(A_T) (s_0 - 2) + \frac{4}{s_0 - 3} W_4^{\mathrm{ext}}(A_T) \mathbf{1}_{0 \in U_{\le T_*} \cup U_T^H}.$$
   - **At $k = 7$ (via $\Lambda_1 \cup \Lambda_2 \cup \Lambda_3$):**
     $$\big|(C_T^H \setminus U_{\le T_*}) \cap \Lambda_7^{\mathrm{cone}}(A_T)\big| \le W_1^{\mathrm{ext}}(A_T) \binom{s_0 - 1}{6} + W_2^{\mathrm{ext}}(A_T) \binom{s_0 - 2}{5} + \frac{1}{35} W_3^{\mathrm{ext}}(A_T) \binom{s_0 - 3}{4} \mathbf{1}_{0 \in U_{\le T_*} \cup U_T^H}.$$

## Description

Removes the $0 \in C_T^H \setminus U_{\le T_*}$ hypothesis from [[S2742]](2) at $k = 3$ and extends the origin-free lower-shell free-cone incidence bounds to $k = 7$ and all odd $k \ge 3$. Because $0 \in C_T^H$ holds only for the single cell $T = H^{(0)}$ ([[S2724]](1)), any proper subcell $T \subsetneq H^{(0)}$ has $0 \in U_T^H$; the directional star stencil $\mathcal{D}(S, i_*) \subseteq \Lambda_1 \cup \Lambda_2 \cup \Lambda_{k+1}$ and the $k = 7$ $\Lambda_1 \cup \Lambda_2 \cup \Lambda_3$ sum identity bypass $y = 0$ completely.

## Evidence

Proved in `attacks/round31-argon/38-lower-shell-free-cone-global-elimination.md` Section 2 (Theorem 2.1) and verified in `scripts/r31_38_free_cone_global_elimination_check.py`.

## History

- 2026-10-22 created and proved in Round 31 Wave 3 by Agent 38.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R13.md`): Minor. All clauses re-derived, including both S2741 branches and the $k=7$ sign table. Only slip: "$k\ge1$" lists $k=1$, excluded by the preamble $k+1\ge4$. |
- 2026-10-30 attacks/round35-repair/W2-F-report.md: S3040 entry dropped; route Theorem 2.1 rests on S2740, S2741, S2742, Lemma 1.1 is not invoked.
- 2026-10-30 attacks/round36-referee/Z1-report.md: route 38 Theorem 2.1 never invokes it; the proof rests on S2740, S2741, S2742.
- 2026-10-30 attacks/round36-referee/Z4-report.md: route 38 never cites S2568; $\mathcal Q_0(A_T)\subseteq A_T$ is S2560(1), already in uses.
- 2026-10-30 Uses the setting and clause 2 at $k=3$ of S2742, which stand; re-pointed to S4130; attacks/round36-referee/Z6-report.md.
