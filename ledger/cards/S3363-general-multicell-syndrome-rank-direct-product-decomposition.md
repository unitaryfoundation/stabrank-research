---
id: S3363
aliases: [S3363]
kind: theorem
title: "General multi-cell syndrome-rank direct-product decomposition on sunflower subflats"
status: refereed
priority: archived
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
agent: 6
uses: [S3360, S3951]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3103, S0001]
proofs: [attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md#thm-22]
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N66.md]
tags: [Dicke, sunflower-subflat, syndrome-rank, direct-product-decomposition, linear-code, multi-cell, round32]
statement_sha: b1a3d9b4b5738233
---

## Statement

In the setting of `S3360` and `S3362`, let $A_l = \{y \in \mathbb{F}_2^n : M_l y = b_l\}$ ($M_l \in \mathbb{F}_2^{c_l \times n}$, $b_l \in \mathbb{F}_2^{c_l}$) be any affine flat in $\mathbb{F}_2^n$. Define the petal syndrome vectors $u_{l, i} := M_l x_i + b_l \in \mathbb{F}_2^{c_l}$ ($1 \le i \le p$), the petal hit set $I_l := \{i \in [p] : x_i \in A_l\} = \{i \in [p] : u_{l, i} = 0\}$ of size $s_l := |I_l| \in \{0, 1, \dots, p\}$, the missed-petal set $J_l := [p] \setminus I_l = \{j \in [p] : u_{l, j} \ne 0\}$ of size $p - s_l$, and the missed-petal syndrome rank $\rho_l := \mathrm{rank}_{\mathbb{F}_2}\{u_{l, j} : j \in J_l\} = \mathrm{rank}_{\mathbb{F}_2}(u_{l, 1}, \dots, u_{l, p}) \in \{0, 1, \dots, p - s_l\}$.
1. **(Universal Missed-Petal Homogeneous Syndrome Equation):** For all $s_l \in \{0, 1, \dots, p\}$, the pullback flat $W_l = \iota^{-1}(F_p \cap A_l) \subseteq \mathrm{Odd}(\mathbb{F}_2^p)$ satisfies
   $$W_l = \left\{c \in \mathrm{Odd}(\mathbb{F}_2^p) : \sum_{j \in J_l} c_j u_{l, j} = 0\right\}, \qquad \text{with } u_{l, j} \ne 0 \ \forall j \in J_l.$$
2. **(Exact Free-Cube $\times$ Distance-$\ge 2$ Linear Code Direct-Product Decomposition for $s_l \ge 1$):** Whenever $s_l = |I_l| \ge 1$, fix any anchor petal $i_0 \in I_l$. Under the coordinate projection $\pi_{i_0} : \mathrm{Odd}(\mathbb{F}_2^p) \xrightarrow{\sim} \mathbb{F}_2^{I_l \setminus \{i_0\}} \times \mathbb{F}_2^{J_l}$ ($c_{i_0} = 1 + |c_{I_l \setminus \{i_0\}}| + |c_{J_l}| \bmod 2$), $W_l$ splits as the exact direct product
   $$\pi_{i_0}(W_l) = \mathbb{F}_2^{I_l \setminus \{i_0\}} \times \mathcal{C}_{l, J_l}, \qquad \mathcal{C}_{l, J_l} := \left\{c_{J_l} \in \mathbb{F}_2^{J_l} : \sum_{j \in J_l} c_j u_{l, j} = 0\right\} \subseteq \mathbb{F}_2^{J_l},$$
   where $\mathbb{F}_2^{I_l \setminus \{i_0\}}$ is a free $(s_l - 1)$-dimensional cube, $\mathcal{C}_{l, J_l} \subseteq \mathbb{F}_2^{J_l}$ is a linear code of minimum distance $d_{\min}(\mathcal{C}_{l, J_l}) \ge 2$ and exact codimension $\rho_l$ in $\mathbb{F}_2^{J_l}$, and
   $$\mathrm{codim}_{F_p}(F_p \cap A_l) = \rho_l = \mathrm{rank}_{\mathbb{F}_2}\big\{u_{l, j} : j \in J_l\big\}, \qquad \dim(F_p \cap A_l) = p - 1 - \rho_l, \qquad \big|F_p \cap A_l\big| = 2^{p - 1 - \rho_l}.$$
3. **(Universal Codimension Identity Across All $s_l \in [0, p]$):** Combining (2) with `S3121(2)` ($s_l = 0$), for every flat $A_l$ and every $s_l \in \{0, 1, \dots, p\}$ such that $F_p \cap A_l \ne \emptyset$, $\mathrm{codim}_{F_p}(F_p \cap A_l) = \rho_l$ identically.

## Description

Extends the non-zero syndrome column-rank law (`S3121`, which treated $s_l = 0$) to arbitrary petal intersection size $s_l = |A_l \cap \mathcal{X}| \in \{0, 1, \dots, p\}$ across multi-cell sunflowers. Because $u_{l, i} = 0$ for all $i \in I_l$, the variables in $I_l$ drop out of the syndrome equation $\sum_{j \in J_l} c_j u_{l, j} = 0$, splitting $W_l \cong \mathbb{F}_2^{I_l \setminus \{i_0\}} \times \mathcal{C}_{l, J_l}$ into a free $(s_l - 1)$-cube times a distance-$\ge 2$ linear code of codimension $\rho_l = \mathrm{rank}\{u_{l, j} : j \in J_l\}$.

## Evidence

Proved in `attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md` Section 2 (Theorem 2.2) and verified across 13,200 configurations in `scripts/r32_06_sunflower_ov4_w_pullback_check.py`.

## History

- 2026-10-26: Created in Round 32 (branch `krypton`) by Agent 06.
- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 06, Agent 06); every step checked. Remark: syndrome equation exact for all $s_l$
- 2026-10-30 attacks/round35-repair/succ-07-report.md: uses at most the setting and clause (1) of S3362, so re-pointed to S3703; status `refereed` unaffected.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: not in krypton route 06; uses S3121 and S2842.
- 2026-10-30 attacks/round35-repair/W2-I-report.md: only the case $s_l = 0$ is used, so S3120 is dropped and S3121 goes to S3951.
- 2026-10-30 Conclusions of S2842 unchanged in S4156; attacks/round36-referee/Z8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N66.md`): Minor. Linear algebra on $\mathrm{Odd}(\mathbb{F}_2^p)$ checks. Clause (3) cites deprecated S3121(2); successor S3951 needs $p \ge 3$, and $p = 2$, $s_l = 0$ is vacuous. |
- 2026-10-31 Per attacks/round36-referee/referee-N66.md, these are never invoked and S3703 appears only in an unsealed route parenthetical; S3360 and S3951 carry the proof.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
