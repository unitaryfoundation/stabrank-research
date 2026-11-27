---
id: S3024
aliases: [S3024]
kind: theorem
title: Incremental block decoupling along nested core-regular hub chains with non-accumulating degree and exchange depth
status: refereed
priority: archived
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0100, S0425, S2620, S2880, S2902, S3881, S3797, S4040, S3783, S4220]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2149, S4241, S4243]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md]
referees: [attacks/round35-repair/referee-R12.md]
tags: [Dicke, incremental-block-decoupling, hub-chain, degree-reset, exchange-depth, round31]
statement_sha: 601970e8aca5392e
---

## Statement

Let $\mathbb{F}_2^n = F_0 \supsetneq F_1 \supsetneq F_2 \supsetneq \dots \supsetneq F_m$ ($m \ge 1$) be a nested chain of affine subflats with $\dim F_m > T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$, and define the disjoint incremental full-support deep blocks
$$\Delta F_1^{\mathrm{deep}} := F_{\mathrm{full}}^{\mathrm{deep}}(F_1), \qquad \Delta F_j^{\mathrm{deep}} := F_{\mathrm{full}}^{\mathrm{deep}}(F_j) \setminus F_{\mathrm{full}}^{\mathrm{deep}}(F_{j-1}) \quad (2 \le j \le m),$$
with $\Delta s_j := |\Delta F_j^{\mathrm{deep}}|$, $\Delta \rho_j := \dim_{\mathbb{Q}(i)} \operatorname{span}\{\tau_l|_{F_j} : l \in \Delta F_j^{\mathrm{deep}}\} \le \Delta s_j$, and $\Delta g_j^{\mathrm{deep}}(x) := \sum_{l \in \Delta F_j^{\mathrm{deep}}} c_l \tau_l(x)$ ($x \in F_j$). Then:
1. **(Incremental Bad-Locus Equivalence and Degree-$3(\Delta s_j - 1)$ Reset at Level $j$):** If $F_{j-1}$ ($j \ge 1$, $g_{\mathrm{full}, F_0}^{\mathrm{deep}} := 0$) satisfies $g_{\mathrm{full}, F_{j-1}}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F_{j-1}$, then on $F_j \subseteq F_{j-1}$:
   $$B_{\mathrm{full}}^{\mathrm{bad}}(F_j) = \big\{x \in F_j : g_{\mathrm{full}, F_j}^{\mathrm{deep}}(x) \notin \varpi^{-e_{\mathrm{sh}}} R\big\} = \big\{x \in F_j : \Delta g_j^{\mathrm{deep}}(x) \notin \varpi^{-e_{\mathrm{sh}}} R\big\},$$
   whose indicator on $F_j$ has Boolean degree $\deg_{\mathbb{F}_2}(\mathbf{1}_{B_{\mathrm{full}}^{\mathrm{bad}}(F_j)}) \le 3(\Delta \rho_j - 1) \le 3(\Delta s_j - 1)$ (independent of $\sum_{i=1}^{j-1} \Delta s_i$). Thus $B_{\mathrm{full}}^{\mathrm{bad}}(F_j) = \emptyset$ whenever $\dim F_j > 3(\Delta \rho_j - 1) + T_* + \lceil\log_2 M\rceil + 1$ and $\max_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F_j)} \dim(A_l \cap F_j) \le \dim F_j - 3(\Delta \rho_j - 1) - \lceil\log_2 M\rceil - 1$.
2. **(Non-Accumulating Exchange Depth Across Levels on $F_m$):** If $B_{\mathrm{full}}^{\mathrm{bad}}(F_j) = \emptyset$ for all $j \in \{1, \dots, m\}$, then each incremental sum satisfies $\Delta g_j^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F_m \subseteq F_j$. Applying [[S3023]](2) independently to each disjoint block $\Delta g_j^{\mathrm{deep}}|_{F_m}$ ($1 \le j \le m$) represents $g_{\mathrm{full}, F_m}^{\mathrm{deep}} = \sum_{j=1}^m \Delta g_j^{\mathrm{deep}}|_{F_m}$ on $F_m$ with maximum $\varpi$-adic depth
   $$e_{\mathrm{sh}} + \max_{1 \le j \le m} a_{\max}\big(V_{\Delta F_j}(F_m)\big) \le e_{\mathrm{sh}} + \max_{1 \le j \le m} a_{\mathrm{full}}(\Delta \rho_j).$$
   In particular, if every incremental step has $\Delta \rho_j \le 3$ (e.g. $\Delta s_j \in \{1, 2, 3\}$), then at **any** chain depth $m \ge 1$ the incremental degree is $\le 6$, the exchange depth is $\le e_{\mathrm{sh}} + 2$, and the subflat slicing inequality on $F_m$ holds whenever $\dim F_m \ge T_* + 3$ (or $\dim F_m \ge T_* + 1$ when all $\Delta \rho_j \le 2$).

## Description

Proves that along any chain of nested 2-adic core-regular hubs $F_1 \supsetneq F_2 \supsetneq \dots \supsetneq F_m$, the full-support deep sector $F_{\mathrm{full}}^{\mathrm{deep}}(F_m) = \bigsqcup_{j=1}^m \Delta F_j^{\mathrm{deep}}$ decouples into its incremental blocks $\Delta F_j^{\mathrm{deep}}$: because $g_{\mathrm{full}, F_{j-1}}^{\mathrm{deep}} \in \varpi^{-e_{\mathrm{sh}}} R$ already holds on $F_{j-1} \supseteq F_j$, both the bad-locus degree $3(\Delta s_j - 1)$ on $F_j$ and the single-flat exchange depth $a_{\mathrm{full}}(\Delta \rho_j)$ on $F_m$ depend only on the maximum incremental block size $\max_j \Delta s_j$, never accumulating with chain depth $m$.

## Evidence

Proved in `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md` Section 3.2 (Theorem 3.2).

## History

- 2026-10-22 created in round 31 wave 3 by Agent 37.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R12.md`): Correct. (1) is S2620(1) plus S2883(1); (2) is induction on $j$, then a lattice statement per block; the $\Delta\rho_j\le3$ slicing uses only the rays of S3023(2a), not the faulty (2b). |
- 2026-10-30 attacks/round35-repair/W2-A-report.md: goes through S3023, closure not invoked directly; $a_{\mathrm{full}}(\Delta\rho)$ is notation there and R12 passes it without S2465.
- 2026-10-30 attacks/round35-repair/W2-F-report.md: S3023 re-pointed to S3881; slicing uses only rank at most 3 rays, the depth display is S0100, no support dimension.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: (1) uses the inclusion of S2883(1), now S4040; the rest is notation, now S3797.
- 2026-10-30 attacks/round35-repair/W3-E-report.md: no step invokes S2900 (R12 reads the proof as S2620(1), S2883(1), S3023(2a)); edge dropped, status unchanged.
- 2026-10-30 The closing slicing of (2) is closure on the subflat $F_m$, which is S3783 at $k\ge2$; attacks/round36-referee/Y1-report.md.
- 2026-10-31 Edge S0183 re-pointed to S4220: block rank 3 uses depth at most 2 on rays of codimension at most 2, its last clause; see attacks/round36-referee/Y6-report.md.
- 2026-10-31 $a_{\rm full}$ is notation here and the slicing uses rank at most 3 rays; neither S2161 nor S2221 is invoked; attacks/round36-referee/Y8-report.md.
- 2026-10-31 S2904 is deprecated and this proof does not need it; see `attacks/round38-prove/P06-report.md`.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
