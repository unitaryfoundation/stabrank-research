---
id: S2621
aliases: [S2621]
kind: theorem
title: Exact outside-layer zero-vanishing and fundamental active-cell Reed-Muller inequality on the full high web
status: refereed
priority: high
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0041, S2620, S4090]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2422]
proofs: [attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N05.md]
superseded_by:
tags: [dicke, outside-layer, zero-vanishing, reed-muller, full-high-web, venn-cell, round31]
statement_sha: 427d20c72868bf6e
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ with arbitrary non-zero complex coefficients $c_l \in \mathbb{C} \setminus \{0\}$. Fix any dimension threshold $T_* \ge 0$, and set $L := \{l \in [M] : \dim A_l \le T_*\}$, $H := \{l \in [M] : \dim A_l > T_*\}$, and $U_{\le T_*} := \bigcup_{l \in L} A_l$. For any non-empty subset $T \subseteq H$ with $A_T = \bigcap_{l \in T} A_l \ne \emptyset$ of dimension $d = \dim A_T$, let $U_T^H := \bigcup_{l \in H \setminus T} (A_T \cap A_l)$, $C_T^H := A_T \setminus U_T^H$, and $g_T^H(x) := \sum_{l \in T} c_l \tau_l(x)$ on $A_T$. Then:
1. **(Exact Outside-Layer Zero Equation and In-Layer Unit Equation on $C_T^H \setminus U_{\le T_*}$):**
   $$g_T^H(x) = \sum_{l \in T} c_l \tau_l(x) = \mathbf{1}_{\Lambda_k}(x) = \begin{cases} 0 & \text{for all } x \in (C_T^H \setminus U_{\le T_*}) \setminus \Lambda_k, \\ 1 & \text{for all } x \in (C_T^H \setminus U_{\le T_*}) \cap \Lambda_k. \end{cases}$$
   Consequently, the exact non-zero indicator polynomial $P_T^{\ne 0}(x) := \mathbf{1}_{g_T^H(x) \ne 0}$ on $A_T$ has $\mathbb{F}_2$-degree $\deg_{\mathbb{F}_2}(P_T^{\ne 0}) \le 2(\rho_T - 1) + r_{\lambda,\mathrm{rel}}(T) \le 3(|T| - 1)$ (`S2620`), satisfies $P_T^{\ne 0}(x) = \mathbf{1}_{\Lambda_k}(x)$ for all $x \in C_T^H \setminus U_{\le T_*}$, and has support contained in $(A_T \cap \Lambda_k) \cup (A_T \cap U_{\le T_*}) \cup U_T^H$.
2. **(Fundamental Active-Cell Reed–Muller Inequality):**
   If $g_T^H \not\equiv 0$ on $A_T$ (which holds in particular whenever $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$), then $P_T^{\ne 0} \not\equiv 0$ on $A_T$, so by `S2620` and `S2420`:
   $$2^{d - 3(|T| - 1)} \le 2^{d - (2(\rho_T - 1) + r_{\lambda,\mathrm{rel}}(T))} \le \big|\operatorname{supp}(P_T^{\ne 0})\big| \le D_k(d) + |A_T \cap U_{\le T_*}| + |U_T^H|.$$
   Conversely, if $D_k(d) + |A_T \cap U_{\le T_*}| + |U_T^H| < 2^{d - (2(\rho_T - 1) + r_{\lambda,\mathrm{rel}}(T))}$, then $P_T^{\ne 0} \equiv 0$ on $A_T$, forcing $g_T^H(x) = 0$ identically for **all** $x \in A_T$ and $(C_T^H \setminus U_{\le T_*}) \cap \Lambda_k = \emptyset$.
3. **(Full-Web Private 1-Cell Outside-Layer Emptiness and Unit Pinning):**
   For every singleton $T = \{l\}$ ($l \in H$), $P_{\{l\}}^{\ne 0} \equiv 1$ on $A_l$ ($\deg = 0$), $(C_{\{l\}}^H \setminus U_{\le T_*}) \setminus \Lambda_k = \emptyset$ for **every** $l \in H$ (both shallow and deep), and if $(C_{\{l\}}^H \setminus U_{\le T_*}) \cap \Lambda_k \ne \emptyset$, then $c_l \in \mu_4$, $\tau_l(x) = \bar{c}_l$ on $C_{\{l\}}^H \setminus U_{\le T_*}$, and $|C_{\{l\}}^H \setminus U_{\le T_*}| \le |A_l \cap \Lambda_k| \le D_k(\dim A_l)$.

## Description

Exploits the exact identity $g_T^H(x) = \mathbf{1}_{\Lambda_k}(x)$ on the full-web punctured cell $C_T^H \setminus U_{\le T_*}$ (without splitting off $H_{\mathrm{sh}}$) together with the relative-phase degree bound $\deg_{\mathbb{F}_2}(P_T^{\ne 0}) \le 3(|T|-1)$ (`S2620`) and the RREF pivot bound $|A_T \cap \Lambda_k| \le D_k(\dim A_T)$ (`S2420`) to establish the unconditional Active-Cell Reed–Muller Inequality for all cell sizes $|T| \ge 1$ and arbitrary $c_l \in \mathbb{C} \setminus \{0\}$.

## Evidence

Proved in `attacks/round31-argon/17-s2422-zero-vanishing-lowdim-cells.md` (Section 2, Theorem 2.1).

## History

- 2026-10-22 created in round 31 Wave 2 by Agent 17.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N05.md`): Correct. All three clauses follow from the pointwise identity on the cell, S2620 and S2420(1). |
- 2026-10-30 attacks/round36-referee/Z2-report.md: clause 2 uses S2420(1), which stands, so re-pointed to S4090; S2421 never invoked (attacks/round36-referee/referee-N05.md).
- 2026-10-30 attacks/round36-referee/Z4-report.md: listed, never invoked (attacks/round36-referee/referee-N05.md). The Z2 line handles S2420 and S2421.
