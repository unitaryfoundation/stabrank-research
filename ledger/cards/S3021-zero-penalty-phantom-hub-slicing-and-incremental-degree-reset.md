---
id: S3021
aliases: [S3021]
kind: theorem
title: Zero-penalty phantom-hub slicing at the ambient threshold T* and incremental degree reset on descendant subflats
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
uses: [S0001, S0047, S0052, S0065, S2342, S2343, S2620, S2621, S2624, S2643, S2669, S2880, S2882, S3020, S3783, S3971, S3797, S4090]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S2346, S4115, S4119]
proofs: [attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md]
referees: [attacks/round35-repair/referee-R12.md]
tags: [Dicke, phantom-hub, zero-penalty-slicing, degree-reset, subflat-closure, round31]
superseded_by: S4119
statement_sha: dd46afc31140bc16
---

## Statement

Let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge k \ge 2$, $c_l \in \mathbb{Q}(i)^\times$), fix a low-flat threshold $T_* \ge k$, and let $F \subseteq \mathbb{F}_2^n$ be any affine flat on which the full-support high sector $F_{\mathrm{full}}^H(F) = \{l \in H : F \subseteq A_l\}$ ($s := |F_{\mathrm{full}}^H(F)| \ge 1$) satisfies the zero-sum phantom identity
$$g_{\mathrm{full}, F}^H(x) = \sum_{l \in F_{\mathrm{full}}^H(F)} c_l \tau_l(x) = 0 \qquad \forall x \in F.$$
Then:
1. **(Complete Deletion Without Single-Flat Exchange or $a_{\mathrm{full}}(F)$ Penalty):** All $s$ pieces in $F_{\mathrm{full}}^H(F)$ cancel to exact zero everywhere on $F$, leaving the exact proper-subflat decomposition
   $$\mathbf{1}_{F \cap \Lambda_k}(x) = \sum_{l \in L(F)} c_l \tau_l(x) \mathbf{1}_{A_l \cap F}(x) + \sum_{l \in F_{\mathrm{prop}}^H(F)} c_l \tau_l(x) \mathbf{1}_{A_l \cap F}(x) \qquad (\forall x \in F),$$
   with $|L(F)| + |F_{\mathrm{prop}}^H(F)| \le M - s$. In particular, if $F_{\mathrm{prop}}^H(F) = \emptyset$, then $F \cap \Lambda_k \subseteq U_{\le T_*}(F)$ and $|F \cap \Lambda_k| \le |L(F)| \cdot D_k(T_*)$ unconditionally for all $\dim F \ge 0$.
2. **(Zero-Penalty Subflat Layer Slicing at the Exact Ambient Threshold $T_*$):** With **no** $a_{\mathrm{full}}(F)$ dimension penalty on $F$, applying [[S2880]] (at $T_* = a_N - 1 + \lceil\frac{k}{2}(e_{\mathrm{sh}}+5)\rceil$), [[S2643]] / [[S2669]] (at $e_{\mathrm{sh}}=0, T_* = a_2 - 1 + \lceil 5k/2\rceil$), and [[S2624]] (at $T_*(\mu_0)$) directly to $F_{\mathrm{prop}}^H(F)$ on $F$ yields:
   $$|F \cap \Lambda_k| \le |L(F)| \cdot D_k(T_*) + h_{\Delta_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F))}(k) \le (M - s) D_k(T_*) + h_{\operatorname{Ov}_3(F_{\mathrm{prop}}^{\mathrm{deep}}(F)) \setminus U_{\le T_*}(F)}(k),$$
   $$|F \cap \Lambda_k| \le |L(F)| \cdot D_k\Big(a_2 - 1 + \big\lceil\tfrac{5k}{2}\big\rceil\Big) + h_{\mathcal{E}_2(F_{\mathrm{prop}}^H(F))}(k) \qquad (\text{at } e_{\mathrm{sh}} = 0),$$
   $$|F \cap \Lambda_k| \le \Big(|L(F)| + \big|\mathcal{F}_{\mathrm{lo}}^{\max}\big(F_{\mathrm{prop}}^{\ge e_{\mathrm{sh}}+3}(F), [3, \mu_0], T_*(\mu_0)\big)\big|\Big) D_k\big(T_*(\mu_0)\big) + h_{\operatorname{Ov}_{\mu_0+1}(F_{\mathrm{prop}}^{\mathrm{deep}}(F)) \setminus U_{\le T_*(\mu_0)}(F)}(k),$$
   where every point in $\operatorname{Ov}_r(F_{\mathrm{prop}}^{\mathrm{deep}}(F))$ has ambient high multiplicity $\ge s + r$ in $H$ and ambient deep multiplicity $\ge |F_{\mathrm{full}}^{\mathrm{deep}}(F)| + r$ in $H_{\mathrm{deep}}$.
3. **(Persistence of Phantom Cancellation and Incremental Degree Reset on Descendant Subflats $F' \subseteq F$):** For every affine subflat $F' \subseteq F$, $F_{\mathrm{full}}^H(F) \subseteq F_{\mathrm{full}}^H(F')$ and
   $$g_{\mathrm{full}, F'}^H(x) = \sum_{l \in \Delta F^H(F' \gets F)} c_l \tau_l(x) \qquad (\forall x \in F'), \qquad \Delta F^H(F' \gets F) := F_{\mathrm{full}}^H(F') \setminus F_{\mathrm{full}}^H(F).$$
   Thus on $F'$, the non-zero indicator $P_{\mathrm{full}, F'}^{\ne 0}(x) = \mathbf{1}_{\{x \in F' : g_{\mathrm{full}, F'}^H(x) \ne 0\}}$ depends only on the $\Delta s := |\Delta F^H(F' \gets F)| = |F_{\mathrm{full}}^H(F')| - s$ incremental full-support pieces and has degree $\deg_{\mathbb{F}_2}(P_{\mathrm{full}, F'}^{\ne 0}) \le 3(\Delta s - 1)$.

## Description

Eliminates the $a_{\mathrm{full}}(F)$ dimension penalty of [[S2883]](2) on every zero-sum phantom hub $F$ ($g_{\mathrm{full}, F}^H \equiv 0$): because $g_{\mathrm{full}, F}^H$ is literally the zero function $0$ on $100\%$ of $F$, it requires zero single-flat exchange and zero Ax-McEliece budget, so the remaining proper-subflat web $F_{\mathrm{prop}}^H(F)$ slices $F \cap \Lambda_k$ at the exact ambient threshold $T_*$. Moreover, the phantom cancellation persists on all subflats $F' \subseteq F$, resetting the effective full-support count to the incremental multiplicity $\Delta s = |F_{\mathrm{full}}^H(F') \setminus F_{\mathrm{full}}^H(F)|$.

## Evidence

Proved in `attacks/round31-argon/37-hub-absorption-tree-ov3-ov4.md` Section 2.1 (Theorem 2.1).

## History

- 2026-10-22 created in round 31 wave 3 by Agent 37.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R12.md`): Minor. Clauses correct. For $\dim F\le T_*$ read $L(F)$ as $\mathcal{A}(F)\setminus F_{\mathrm{full}}^H(F)$, or $\lvert L(F)\rvert+\lvert F_{\mathrm{prop}}^H\rvert\le M-s$ fails. Slicing on $F$ needs S0052 f
- 2026-10-30 attacks/round35-repair/W2-A-report.md: (2) applies S0052 on $F$ to $F\cap\Lambda_k$ at ambient $a_N$, which only the flat form states; keeps R12 verdict Minor.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: the cancellation in clause 1 is S2622(3), held by S3971(3) with $T$ the full-support set and $F$ the flat.
- 2026-10-30 attacks/round35-repair/W3-B-report.md: notation only; route 37 Theorem 2.1 names S2883(2) as motivation and never invokes it, since $g\equiv0$ needs no exchange.
- 2026-10-30 attacks/round36-referee/Z2-report.md: the bound $|F\cap\Lambda_k|\le|L(F)|D_k(T_*)$ uses S2420(1), which stands; re-pointed to S4090.
- 2026-10-30 attacks/round36-referee/Z4-report.md: the third display of clause 2 needs S2624(2) on $H_{\ge e_{sh}+3}$ at $\mu_0\ge3$, unproved. S4119 keeps all other clauses.
