---
id: S3225
kind: theorem
title: "Four equivalent structural routes to S0351, S0045, and S0622 implies S0023 via Wave 2 flagships"
status: stated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0004, S0303, S0623, S2343, S2665, S2669, S2687, S2890, S4043, S4044, S4045, S4066, S4117, S4142, S4143, S4147]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S4422, S2107]
proofs: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, super-quadratic, synthesis, hub-elimination, valuation-induction, layer-hull]
statement_sha: 2d1559e936f1e13d
---

## Statement

Fix $k \in \{3, 5\}$, set $e_{\mathrm{sh}} = 0$ and $T_* = a_N - 1 + \lceil 5k/2 \rceil = k\lceil\log_2 n\rceil + O(k)$, and let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an optimal stabilizer decomposition of $|D^n_k\rangle$ of size $M = \chi(D^n_k)$. Then each of the following four structural conditions implies $\chi(D^n_k) = \Omega_{k,\delta}\big(n^{2+\epsilon_0} / (\log n)^k\big)$ (settling [[S0622]] and [[S0023]], and settling [[S0045]] at $k = 5$):

1. **(Route A — Pruned $(2+1)$-Triple & 4-Overlap Hull Capacity Bound, `S2643` + `S2687` + `S2825` + `S2826` + `S3222`):**
   For some 4-way hull dimension cutoff $d_4^{\mathrm{hull}} = O_k(\log n)$ and $d_{\mathrm{cut}}^{\mathrm{hull}}(3) = d_4^{\mathrm{hull}} + k + 8 + \lceil\log_2 M\rceil = O_k(\log n)$, the surviving $(2+1)$-triples $\mathcal{T}_{\mathrm{surv}}^{\le d_{\mathrm{cut}}^{\mathrm{hull}}(3)}$ (with $e_1 = e_2 > e_3 \ge 3$ and $\delta \in \{1, 2\}$) and 4-overlaps above $d_4^{\mathrm{hull}}$ satisfy
   $$\big|\mathcal{T}_{\mathrm{surv}}^{\le d_{\mathrm{cut}}^{\mathrm{hull}}(3)}\big| \cdot D_k\!\big(d_{\mathrm{cut}}^{\mathrm{hull}}(3)\big) + \big|\mathcal{F}_4^{\mathrm{hull}, \le d_4^{\mathrm{hull}}}\big| \cdot D_k(d_4^{\mathrm{hull}}) + h_{\operatorname{Ov}_4^{> d_4^{\mathrm{hull}}}(H_{\mathrm{deep}}) \setminus U_{\le T_*}}(k) \le (1 - \delta)\binom{n}{k}.$$
2. **(Route B — Shell-Stratified Inter-Shell Transfer Bound, `S2665` + `S2669` + `S2670` + `S2671`):**
   After top-shell valuation induction down to $e = 2$, the inter-shell transfer defect $\mathcal{E}_2 \subseteq (\operatorname{Ov}_2(H_{\ge 3}) \cap \operatorname{Ov}_3(H_{\ge 1})) \setminus U_{\le T_*}$ satisfies $h_{\mathcal{E}_2}(k) \le (1 - \delta)\binom{n}{k}$.
3. **(Route C — Telescoping Hub-Elimination Tree or Core-Regular Hub Cover, `S2887` + `S2889` + `S2890`):**
   There exists a telescoping coset hub-elimination tree $\mathcal{T}$ of leaf count $|\mathcal{L}_{\mathrm{term}}| \le n^{k - 2 - \epsilon_0}$ (or $B \le n^{k - 2 - \epsilon_0}$ core-regular intersection hubs $A_*^{(1)}, \dots, A_*^{(B)}$) on which the residual proper-subflat discrepancy $\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}})$ has degree-$k$ shadow at most $(1 - \delta)\binom{n}{k}$.
4. **(Route D — Iterated Free-Cone Coordinate Subcube Cascade, `S2884` + `S2886` + `S2890`):**
   The iterated free-cone subcube cascade $\mathbb{F}_2^n = \mathcal{Q}_0 \supsetneq \dots \supsetneq \mathcal{Q}_R \cong \mathbb{F}_2^{n_R}$ reaches a subcube of dimension $n_R \ge n^{(2+\epsilon_0)/k}$ on which $g_{\mathrm{full}, \mathcal{Q}_R}^{\mathrm{deep}}(x) \in R$ and $h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(\mathcal{Q}_R))}(k) \le (1 - \delta)\binom{n_R}{k}$.

## Proof

Route A follows from `S3220` and `S3222` combined with `S2687`(2) and `S2825`–`S2826`. Route B follows from `S2669`–`S2671` and `S3220`. Routes C and D follow from `S2887`, `S2889`, and `S2890` combined with `S3220`. $\blacksquare$

## History

- 2026-10-30 attacks/round35-repair/W3-B-report.md: Routes C, D rest on S2890, now stated; proved at $a_{\mathrm{full}}\le2$ by S4043, S4044, S4045. Routes A, B are W3-C and W3-D's.
- 2026-10-30 attacks/round35-repair/W3-C-report.md: S2805 edge dropped; route 47 Thm 4.5 never invokes it; its routes go through S3220, S3222, S2669-S2671, S2887, S2889, S2890.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: Route A in hull capacities needs S2826(1), false. It holds with dimensions (S2687(2)) or with the term of S4066. Route B needs S2669 only.
- 2026-10-30 attacks/round36-referee/Z4-report.md: Route A names S2643; S4117 is its corrected form with threshold $a_N$.
- 2026-10-30 attacks/round36-referee/Z7-report.md: Route A needs S3222(1),(6), S2825's single step and S3220; all stand in S4143, S4142, S4147. Status stays stated.
- 2026-10-30 Route 47 Thm 4.5 proof never invokes S2865; its routes go through S3220, S3222, S2669 to S2671, S2887, S2889, S2890; attacks/round36-referee/Z8-report.md.
- 2026-10-31 Route B is S4065, Route A has an undefined family and holds in ambient form, Routes C, D have S2890's gap and follow from S2107; see attacks/round38-prove/P11-report.md.
