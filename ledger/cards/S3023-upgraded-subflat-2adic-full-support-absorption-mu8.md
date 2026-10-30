---
id: S3023
aliases: [S3023]
kind: theorem
title: Upgraded subflat 2-adic full-support absorption through multiplicity 8 via degree 3(s-1) and relative-fibre characters
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S0052, S0100, S0183, S0421, S0425, S2161, S2162, S2221, S2240, S2342, S2343, S2421, S2465, S2620, S2880, S2883, S2900, S2902, S2904, S3783]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2107, S2149, S2346]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md]
referees: []
tags: [dicke, subflat-closure, full-support-absorption, multiplicity-8, relative-fibre, ax-mceliece, round31]
superseded_by: S3881
statement_sha: d715ba202ae351d6
---

## Statement

Let $F \subseteq \mathbb{F}_2^n$ be an affine flat of dimension $d = \dim F > T_* := a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$ ($e_{\mathrm{sh}} \ge 0$, $a_N = \lceil\log_2\binom{n}{k}\rceil$). Let $F_{\mathrm{full}}^{\mathrm{deep}}(F) = \{l \in H_{\mathrm{deep}} : F \subseteq A_l\}$ have size $s_{\mathrm{deep}} := |F_{\mathrm{full}}^{\mathrm{deep}}(F)| \ge 1$, set $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) := \sum_{l \in F_{\mathrm{full}}^{\mathrm{deep}}(F)} c_l \tau_l(x)$ ($x \in F$), and let $\rho_{\mathrm{deep}} := \dim_{\mathbb{Q}(i)} \operatorname{span}\{\tau_l|_F : l \in F_{\mathrm{full}}^{\mathrm{deep}}(F)\} \in [1, s_{\mathrm{deep}}]$ with relative linear-part rank $r_{\lambda, \mathrm{rel}} \in [0, \rho_{\mathrm{deep}} - 1]$ ([[S2620]]). Then:
1. **(Degree-$3(s_{\mathrm{deep}}-1)$ Bad-Locus Congruence on $F$):** The bad locus $B_{\mathrm{full}}^{\mathrm{bad}}(F) := \{x \in F : g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \notin \varpi^{-e_{\mathrm{sh}}} R\}$ has Boolean degree $\le 2(\rho_{\mathrm{deep}} - 1) + r_{\lambda, \mathrm{rel}} \le 3(\rho_{\mathrm{deep}} - 1) \le 3(s_{\mathrm{deep}} - 1)$ on $F$ ([[S2620]](1)) and satisfies $B_{\mathrm{full}}^{\mathrm{bad}}(F) \subseteq U_{\le T_*}(F) \cup \bigcup_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)} (A_l \cap F)$. If $d > 2(\rho_{\mathrm{deep}} - 1) + r_{\lambda, \mathrm{rel}} + T_* + \lceil\log_2 M\rceil + 1$ and $\max_{l \in F_{\mathrm{prop}}^{\mathrm{deep}}(F)} \dim(A_l \cap F) \le d - (2(\rho_{\mathrm{deep}} - 1) + r_{\lambda, \mathrm{rel}}) - \lceil\log_2 M\rceil - 1$, then $B_{\mathrm{full}}^{\mathrm{bad}}(F) = \emptyset$ and $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F$.
2. **(Full-Support Exchange Absorption on $F$ through $\rho_{\mathrm{deep}} \le 8$):** Suppose $g_{\mathrm{full}, F}^{\mathrm{deep}}(x) \in \varpi^{-e_{\mathrm{sh}}} R$ for all $x \in F$. Then the subflat slicing inequality
   $$|F \cap \Lambda_k| \le h_{F \cap \Lambda_k}(k) \le |L(F)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k) \le |L(F)| \cdot D_k(T_*) + h_{\operatorname{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F)) \setminus U_{\le T_*}(F)}(k)$$
   holds at the unchanged threshold $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 5)\rceil$ whenever $d = \dim F$ satisfies any of:
   - **(a) Zero-Threshold-Increase Regime ($\rho_{\mathrm{deep}} \in \{1, 2, 3\}$):** $d \ge T_* + 1$ for $\rho_{\mathrm{deep}} \in \{1, 2\}$ ([[S0421]], [[S0425]]), or $d \ge \min(T_* + 3,\, a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + 6)\rceil)$ for $\rho_{\mathrm{deep}} = 3$ ([[S0183]], [[S0425]]);
   - **(b) Unsplit Single-Flat Log-Law Regime ($\rho_{\mathrm{deep}} \le 8$):** $d \ge a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}} + a_{\mathrm{full}}(F) + 3)\rceil$, where $a_{\mathrm{full}}(F) \le 4$ for $\rho_{\mathrm{deep}} \in \{4, 5\}$ ([[S0425]], [[S2161]]) and $a_{\mathrm{full}}(F) \le 6 = 2\lceil\log_2 \rho_{\mathrm{deep}}\rceil$ for $\rho_{\mathrm{deep}} = 6$ ([[S2465]]) and for $\rho_{\mathrm{deep}} \in \{7, 8\}$ in the regimes of [[S2902]] and [[S2904]];
   - **(c) Unconditional Relative-Fibre Character Regime for All $1 \le \rho_{\mathrm{deep}} \le 8$ ([[S2900]], [[S2162]], [[S2221]]):** **unconditionally for all $1 \le \rho_{\mathrm{deep}} \le 8$** (with zero fibre-rank hypotheses) whenever
     $$d \ge r_{\lambda, \mathrm{rel}} + a_N - 1 + \left\lceil \frac{k}{2}\big(e_{\mathrm{sh}} + a_{\mathrm{char}}^{\mathbb{R}}(\rho_{\mathrm{deep}}) + 3\big) \right\rceil,$$
     where $a_{\mathrm{char}}^{\mathbb{R}}(1) = 0$, $a_{\mathrm{char}}^{\mathbb{R}}(2) = a_{\mathrm{char}}^{\mathbb{R}}(3) = 2$, $a_{\mathrm{char}}^{\mathbb{R}}(4) = a_{\mathrm{char}}^{\mathbb{R}}(5) = a_{\mathrm{char}}^{\mathbb{R}}(6) = 4$, and $a_{\mathrm{char}}^{\mathbb{R}}(7) = a_{\mathrm{char}}^{\mathbb{R}}(8) = 6$.

## Description

Upgrades [[S2883]] by (1) lowering the bad-locus degree from $3 s_{\mathrm{deep}}$ to $2(\rho_{\mathrm{deep}}-1) + r_{\lambda, \mathrm{rel}} \le 3(s_{\mathrm{deep}}-1)$ via [[S2620]], (2) showing that $\rho_{\mathrm{deep}} \in \{1, 2, 3\}$ (all pair and triple hubs!) has exchange depth $\le 2$ ([[S0183]], [[S0425]]) and thus requires zero increase over $T_*$, (3) incorporating the $\mu_4$ single-flat log law $a_{\mathrm{full}}(F) \le 6$ for $\rho_{\mathrm{deep}} \in \{6, 7, 8\}$ from [[S2465]], [[S2902]], and [[S2904]], and (4) proving an unconditional relative-fibre character absorption bound for all $\rho_{\mathrm{deep}} \le 8$ via [[S2900]], [[S2162]], and [[S2221]].

## Evidence

Proved in `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md` Section 3.1 (Theorem 3.1).

## History

- 2026-10-22 created in round 31 wave 3 by Agent 37.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R12.md`): Gap. Clauses (1), (2a), (2c) hold. (2b): $a_{\max}$ is measured against $L_S(V)$, whose rays may be proper subflats, so "rays of dimension $d$ and depth $\le e_{\mathrm{sh}}+a_{\mathrm{full}}(F)$" fails; e
- 2026-10-30 attacks/round35-repair/W2-A-report.md: (2a), (2c) use the closure on $F$; W2-F supersedes the card by S3880-S3882, which use no S2465.
- 2026-10-30 attacks/round35-repair/W2-F-report.md: Gap; clauses (1), (2a), (2c) become S3880, S3881, S3882, with $k\ge3$ in the unsplit branch and (2c); (2b) has no successor, stays unproved, not refuted.
