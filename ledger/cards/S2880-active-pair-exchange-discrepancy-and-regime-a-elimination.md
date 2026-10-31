---
id: S2880
aliases: [S2880]
kind: theorem
title: Active pair-exchange discrepancy formula and automatic Regime-A 3-cell elimination off U_<=T*
status: refereed
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S2240, S2242, S2342, S0041, S4080, S3783]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346]
proofs: [attacks/round31-argon/30-telescoping-coset-hub-elimination.md#sec-1, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md, attacks/round36-referee/referee-N14.md]
tags: [dicke, pair-web-exchange, discrepancy-locus, 3-cell, regime-a, round31]
statement_sha: a489850c9f958c5f
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ be an exact stabilizer decomposition on $\mathbb{F}_2^n$ ($n \ge k \ge 2$) with $\varpi^3$-normalized coefficients $c_l = \varpi^{-e_l}(1 + \varpi^3 r_l)$ ($r_l \in R = \mathbb{Z}_{(2)}[i]$, $\varpi = 1+i$; [[S2342]]). Fix an integer shallow cutoff $e_{\mathrm{sh}} \ge 0$ and dimension threshold $T_* \ge k$, and partition $H_{\mathrm{deep}} = \{l \in H : e_l \ge e_{\mathrm{sh}} + 1\} = H_{\le e_{\mathrm{sh}}+2} \sqcup H_{\ge e_{\mathrm{sh}}+3}$, where $H_{\le e_{\mathrm{sh}}+2} = \{l \in H_{\mathrm{deep}} : e_l \in \{e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2\}\}$ and $H_{\ge e_{\mathrm{sh}}+3} = \{l \in H_{\mathrm{deep}} : e_l \ge e_{\mathrm{sh}}+3\}$. Define the extended deep-pair graph $\widehat{\Gamma}_2^{\mathrm{deep}}$ on $H_{\ge e_{\mathrm{sh}}+3}$ with an edge $\{l_1, l_2\}$ whenever $e_{l_1} = e_{l_2} \ge e_{\mathrm{sh}} + 3$ and either $C_{\{l_1, l_2\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ or there exists $l_3 \in H_{\le e_{\mathrm{sh}}+2}$ with $e_{l_1} = e_{l_2} \ge e_{l_3} + 3$ and $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$. Then:
1. **(Shallow Difference Locking on $\widehat{\Gamma}_2^{\mathrm{deep}}$):** For each connected component $\mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})$ with chosen root $r_{\mathcal{K}} \in \mathcal{K}$, setting $\tilde{c}_l := c_l$ for $l \in H_{\le e_{\mathrm{sh}}+2}$ and $\tilde{c}_l := c_l - c_{r_{\mathcal{K}}}$ for $l \in \mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})$ gives $\tilde{c}_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$ for all $l \in H_{\mathrm{deep}}$.
2. **(Exact Pointwise Discrepancy Identity):** For $\widetilde{G}_H(x) := \sum_{l \in H_{\mathrm{sh}}} c_l \tau_l(x)\mathbf{1}_{A_l}(x) + \sum_{l \in H_{\mathrm{deep}}} \tilde{c}_l \tau_l(x)\mathbf{1}_{A_l}(x)$ and every $x \in \mathbb{F}_2^n \setminus U_{\le T_*}$,
   $$\mathbf{1}_{\Lambda_k}(x) - \widetilde{G}_H(x) = \sum_{\mathcal{K} \in \mathrm{Comp}(\widehat{\Gamma}_2^{\mathrm{deep}})} c_{r_{\mathcal{K}}} \sum_{l \in T_{\mathrm{deep}}(x) \cap \mathcal{K}} \tau_l(x).$$
3. **(Automatic Elimination of Shallow-Shell and Regime-A 3-Cells):** The active discrepancy locus $\Delta_3(H_{\mathrm{deep}}) := \{x \in \operatorname{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*} : \widetilde{G}_H(x) \ne \mathbf{1}_{\Lambda_k}(x)\}$ excludes all cells with $T_{\mathrm{deep}}(x) \subseteq H_{\le e_{\mathrm{sh}}+2}$, all Regime-A 3-cells $C_{\{l_1, l_2, l_3\}}^{\mathrm{deep}} \setminus U_{\le T_*}$ with $e_{l_1} = e_{l_2} \ge e_{l_3} + 3$ and $e_{l_3} \in \{e_{\mathrm{sh}}+1, e_{\mathrm{sh}}+2\}$, and all points $x$ where each $T_{\mathrm{deep}}(x) \cap \mathcal{K}$ partitions into anti-aligned pairs $\tau_u(x) + \tau_v(x) = 0$. At $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}}+5)\rceil$, for every cover $E_{\mathrm{ov}} \supseteq \Delta_3(H_{\mathrm{deep}})$,
   $$\binom{n}{k} \le |L| \cdot D_k(T_*) + h_{\Delta_3(H_{\mathrm{deep}})}(k) \le |L| \cdot D_k(T_*) + h_{E_{\mathrm{ov}}}(k).$$

## Description

Sharpens [[S2343]] and [[S2346]] by deriving the exact pointwise discrepancy formula for component-collapsed pair-web exchange under $\varpi^3$-normalization ([[S2342]]). Because pieces in $H_{\le e_{\mathrm{sh}}+2}$ already satisfy $c_l \in \varpi^{-(e_{\mathrm{sh}}+2)} R$, keeping $\tilde{c}_l = c_l$ on $H_{\le e_{\mathrm{sh}}+2}$ and adding Regime-A 3-cell leader pairs ([[S2401]](2)) to $\widehat{\Gamma}_2^{\mathrm{deep}}$ makes $\mathbf{1}_{\Lambda_k}(x) - \widetilde{G}_H(x)$ vanish identically on all cells in $H_{\le e_{\mathrm{sh}}+2}$ and on all Regime-A 3-cells with $e_3 \le e_{\mathrm{sh}}+2 < e_3+3 \le e_1=e_2$.

## Evidence

Proved in `attacks/round31-argon/30-telescoping-coset-hub-elimination.md` Section 1 (Theorem 1.1).

## History

- 2026-10-22 created in round 31 wave 2 by Agent 30.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: the Type II step cites S2344(3) and S2401(2) at gap $\ge3$; S2401(2) suffices and is already in uses.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N14.md`): Minor. Every clause checks. S0052 as sealed lacks the exceptional set and the threshold; its proof (Thm 4.2) reruns verbatim with $U_{\le T_*}\cup\Delta_3$. The S2344(3) citation is replaced by S2401(2). |
- 2026-10-30 attacks/round36-referee/Z1-report.md: Regime-A edges use S2401(2), now S4080(2).
- 2026-10-30 N14: S2343 is not invoked logically, the last step needs the exceptional-set form S3783, and S2401(2) replaces the route's S2344(3), attacks/round36-referee/Z9-report.md.
- 2026-10-30 The last step is S3783, already in uses (N14); attacks/round36-referee/Y1-report.md.
