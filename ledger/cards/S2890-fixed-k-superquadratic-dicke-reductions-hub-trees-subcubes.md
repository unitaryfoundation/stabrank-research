---
id: S2890
aliases: [S2890]
kind: theorem
title: Fixed-k (k = 3, 5) super-quadratic Dicke rank reductions via telescoping hub trees and free-cone subcube cascades
status: stated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0303, S0623, S2140, S2880, S4043, S4044, S4045, S0041]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346, S3891, S3892, S4422, S2107]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-6, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [Dicke, fixed-k, k3, k5, superquadratic-reduction, telescoping-tree, subcube-cascade, round31]
statement_sha: a4a4472871f47aaa
---

## Statement

Fix $k \in \{3, 5\}$, let $e_{\mathrm{sh}} = 0$, and set $T_* = a_2 - 1 + \lceil 5k/2\rceil = O(k\log n)$. Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an optimal stabilizer decomposition of $D^n_k$ of size $M = \chi(D^n_k)$.
1. **(Telescoping Hub-Tree Criterion):** If there exists a telescoping hub-elimination tree $\mathcal{T}$ ([[S2887]]) of size $|\mathcal{L}_{\mathrm{term}}| \le n^{k - 2 - \epsilon_0}$ ($\epsilon_0 > 0$) such that $\sum_{v \in \mathcal{L}_{\mathrm{reg}}} h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F_v))}(k) \le (1 - \delta)\binom{n}{k}$ for some $\delta > 0$, then
   $$\chi(D^n_k) \ge \frac{\delta \binom{n}{k}}{|\mathcal{L}_{\mathrm{term}}| \cdot D_k(T_*)} - 1 = \Omega_{k, \delta}\!\left(\frac{n^{2+\epsilon_0}}{(\log n)^k}\right).$$
2. **(Additive Core-Regular Hub Criterion):** If $\Delta_3(H_{\mathrm{deep}})$ is covered by $B \le n^{k - 2 - \epsilon_0}$ core-regular intersection hubs $A_*^{(1)}, \dots, A_*^{(B)}$ ([[S2889]]) with $|\Delta_{3, \mathrm{rem}}^{\mathrm{in}}| + \sum_{b=1}^B h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(A_*^{(b)}))}(k) + h_{\Delta_3^{\mathrm{out}}(H_{\mathrm{deep}})}(k) \le (1 - \delta)\binom{n}{k}$, then
   $$\chi(D^n_k) \ge \frac{\delta \binom{n}{k}}{(B + 1) D_k(T_*)} = \Omega_{k, \delta}\!\left(\frac{n^{2+\epsilon_0}}{(\log n)^k}\right).$$
3. **(Free-Cone Subcube Cascade Criterion):** If the iterated free-cone subcube cascade $\mathbb{F}_2^n = \mathcal{Q}_0 \supsetneq \dots \supsetneq \mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ ([[S2886]]) reaches a subcube of dimension $n_R \ge n^{(2+\epsilon_0)/k}$ ($n_R \ge n^{2/3 + \epsilon_0/3}$ at $k = 3$, or $n_R \ge n^{2/5 + \epsilon_0/5}$ at $k = 5$) on which $g_{\mathrm{full}, \mathcal{Q}_R}^{\mathrm{deep}}(x) \in R$ and $h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R))}(k) \le (1 - \delta)\binom{n_R}{k}$, then
   $$\chi(D^n_k) \ge \frac{\delta \binom{n_R}{k}}{D_k(T_*)} + \sum_{i=1}^R r_i = \Omega_{k, \delta}\!\left(\frac{n^{2+\epsilon_0}}{(\log n)^k}\right).$$
In each of (1), (2), and (3), [[S0623]] implies $\chi(T^{\otimes m}) = \Omega(m^{2+\epsilon'})$ ([[S0023]]).

## Description

Specializes the telescoping hub-elimination tree ([[S2887]]), the outer-branch-free additive hub bound ([[S2889]]), and the iterated free-cone subcube cascade ([[S2886]]) to fixed $k \in \{3, 5\}$, giving explicit sufficient conditions on the hub count $B \le n^{k-2-\epsilon_0}$ or terminal free-cone subcube dimension $n_R \ge n^{(2+\epsilon_0)/k}$ that yield $\chi(D^n_k) \ge n^{2+\epsilon}$.

## Evidence

Proved in `attacks/round31-argon/30-telescoping-coset-hub-elimination.md` Section 6 (Theorem 6.1).

## History

- 2026-10-22 created in round 31 wave 2 by Agent 30.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: missing step is the bound on $M$ at nodes with $a_{\mathrm{full}}\ge3$ outside S3885. Proved at $a_{\mathrm{full}}\le2$: S4043, S4044, S4045. Not refuted: $M$ is optimal.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: route 30 Thm 6.1 cites S2345 only for $D_k(T_*)=\Theta((\log n)^k)$, which is S0041's $D_k$.
- 2026-10-31 Node bound now proved up to $a_{\mathrm{full}}\le\frac2ka_N$ (S4422), and rates follow from S2107; sealed display beyond that and $\sum r_i$ stay open; see attacks/round38-prove/P11-report.md.
