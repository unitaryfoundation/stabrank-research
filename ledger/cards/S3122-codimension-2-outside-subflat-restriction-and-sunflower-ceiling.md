---
id: S3122
aliases: [S3122]
kind: theorem
title: "Codimension-2 outside-subflat maximal-monomial restriction, sunflower Kraft inequality, and sunflower dimension ceiling"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
agent: 42
uses: [S0425, S2142, S2303, S2545, S2620, S2621, S2822, S2824, S2825, S2841, S2842, S2882, S3120, S3121]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-31]
referees: []
tags: [Dicke, sunflower-subflat, maximal-monomial, kraft-inequality, sinha-lovitz, downward-induction, round31]
superseded_by: S3954
statement_sha: 4f168c517f0f9035
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ ($k \ge 2$), fix $T_* \ge 1$, and let $T \subseteq H$ ($|T| = m \ge 1$) be an active high cell containing a $p$-sunflower $\{x_1, \dots, x_p\} \subseteq \Omega_T^\circ \cap \Lambda_k$ ($p \ge 3$) spanning $F_p = \mathrm{aff}_{\mathbb{F}_2}(x_1, \dots, x_p) \cong \mathrm{Odd}(\mathbb{F}_2^p)$ of dimension $p - 1$. Set $r_T(F_p) := \deg_{\mathbb{F}_2}(P_T^{\ne 0}|_{F_p}) \le 2(\rho_T(F_p) - 1) + r_{\lambda, \mathrm{rel}}(T, F_p) \le 3(|T| - 1)$ (`S2620`) and $\psi_*(m) := \min\big(3(m - 1),\; \lceil 12\sqrt{m\log_2(2m)} \rceil\big)$.
1. **(Direct Reed–Muller and Sinha–Lovitz Support on $F_p$ with Linear $\Lambda_k$-Footprint $p$):** Because $g_T^H(x_i) = 1 \ne 0$ for all $1 \le i \le p$, $P_T^{\ne 0}|_{F_p} \not\equiv 0$ on $F_p \cong \mathbb{F}_2^{p-1}$, and
   $$\max\!\big(2^{p - 1 - r_T(F_p)},\; 2^{p - 1 - \psi_*(m)}\big) \le \big|\mathrm{supp}_{F_p}(P_T^{\ne 0})\big| \le p + \big|(F_p \setminus \Lambda_k) \cap U_{\le T_*}\big| + \sum_{\substack{l' \in H \setminus T \\ F_p \cap A_{l'} \ne \emptyset}} 2^{p - 1 - \rho_{l'}},$$
   where every non-empty term has $\rho_{l'} = \mathrm{codim}_{F_p}(F_p \cap A_{l'}) \ge 2$ (`S3121`).
2. **(Codimension-2 Maximal-Monomial Outside-Subflat Restriction on $F_p^{\{i_1, i_2\}}$):** If $p - 1 \ge r_T(F_p) + 2$, choosing a maximal-degree monomial $\prod_{j \in S_*} c_j$ of $P_T^{\ne 0} \circ \iota$ ($S_* \subseteq [p-1]$, $|S_*| = r_T(F_p)$), for every pair $\{i_1, i_2\} \subseteq [p-1] \setminus S_*$ the restriction $P_T^{\ne 0}|_{F_p^{\{i_1, i_2\}}}$ to the $(p-3)$-dimensional outside subflat $F_p^{\{i_1, i_2\}} \subseteq F_p \setminus \Lambda_k$ ($F_p^{\{i_1, i_2\}} \cap \Lambda_k = \emptyset$) is non-zero of exact degree $r_T(F_p)$ and satisfies
   $$\big|\big\{y \in F_p^{\{i_1, i_2\}} : g_T^H(y) \ne 0\big\}\big| \ge \max\!\Big(2^{p - 3 - r_T(F_p)},\; 2^{p - 3 - \psi_*(m)}\Big),$$
   $$\sum_{\substack{l' \in H \setminus T \\ F_p^{\{i_1, i_2\}} \cap A_{l'} \ne \emptyset}} 2^{-\mathrm{codim}_{F_p^{\{i_1, i_2\}}}(F_p^{\{i_1, i_2\}} \cap A_{l'})} \ge 2^{-\psi_*(|T|)} - |L| \cdot 2^{T_* - (p - 3)}.$$
3. **(Sunflower Downward-Induction Dimension Ceiling Paying Codimension $2$ Instead of $k+1$):** If every active superset $T' \supsetneq T$ in $H$ meeting $(F_p \setminus \Lambda_k) \setminus U_{\le T_*}$ satisfies $\dim(A_{T'} \cap F_p) \le d_{\mathrm{sf}}(|T| + 1)$, then
   $$p - 1 = \dim F_p \le d_{\mathrm{sf}}(|T| + 1) + \psi_*(|T|) + \lceil \log_2 M \rceil + 2.$$

## Description

Improves `S2824` and `S2825` on $p$-sunflower subflats $F_p \cong \mathrm{Odd}(\mathbb{F}_2^p)$ by exploiting `S3120` ($F_p \cap \Lambda_k \cong \Lambda_1(\mathbb{F}_2^p)$): instead of pinning $k+1$ pivot coordinates to escape $\Lambda_k$, pinning just $2$ coordinates $c_{i_1} = c_{i_2} = 1$ outside a maximal monomial of $P_T^{\ne 0} \circ \iota$ places $100\%$ of $F_p^{\{i_1, i_2\}}$ outside $\Lambda_k$ while preserving the exact degree of $P_T^{\ne 0}$, cutting the per-step codimension loss from $k + 1$ to $2$ (independent of $k$) and replacing $3|T|$ by $\psi_*(|T|) = \min(3(|T|-1), \lceil 12\sqrt{|T|\log_2(2|T|)}\rceil)$.

## Evidence

Proved in `attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md` Section 3 (Theorem 3.1).

## History

- 2026-10-22: Created in Round 31 Wave 3 (branch `argon`) by Agent 42.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R16.md`): Overclaimed. (1), (2) correct. (3) needs $d_{\mathrm{sf}}(|T|+1)\ge T_*$, dropped from the card: false with vacuous hypothesis and $d_{\mathrm{sf}}=0$. With it (3) holds; skipped case $p-1<r_T+2$ repaired. |
- 2026-10-30 attacks/round35-repair/W2-I-report.md: (3) needs $d \ge T_*$, and the skipped small-$p$ case is repaired in the note; successors S3953, S3954.
