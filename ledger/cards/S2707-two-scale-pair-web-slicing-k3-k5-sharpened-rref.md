---
id: S2707
aliases: [S2707]
kind: theorem
status: deprecated
priority: high
title: "Two-scale pair-web slicing at k = 3 and k = 5 with sharpened RREF reduced-flat bounds"
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
author: round31-argon-21
uses: [S0047, S2243, S2244, S2544, S2560, S2562, S2565, S2702]
related: [S0023, S0045, S0351, S0622, S2149, S2705]
proofs: [attacks/round31-argon/21-column-class-meet-3way-k3.md]
tags: [Dicke, third-layer, fifth-layer, two-scale-slicing, pair-web, rref-bound]
superseded_by: S3832
statement_sha: 542823b5989e7dea
---

## Statement

In the setting of [[S2565]], let $\mathbf{1}_{\Lambda_k} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ for $k \in \{3, 5\}$, fix $e_{\mathrm{sh}} = 2$, and let $T_1 \ge T_2 \ge T_* = a_N + \lceil 7k/2 \rceil$ be dimension thresholds, with $L_{T_1} = \{l \in [M] : \dim A_l \le T_1\}$, $H_{\mathrm{deep}}^{> T_1} = \{l \in [M] : \dim A_l > T_1,\ v_\varpi(c_l) \le -3\}$, and $U_{T_1, T_2}^{\mathrm{pair}} = U_{\le T_1} \cup \bigcup_{P \in \binom{H_{\mathrm{deep}}^{> T_1}}{2}: \dim A_P \le T_2} A_P$.

1. **(Specialization to $k = 3$ and Polynomial Dimension Forcing):** For any cover $E_{\mathrm{ov}} \subseteq \mathbb{F}_2^n$ of $\mathrm{Ov}_3(H_{\mathrm{deep}}^{> T_1}) \setminus U_{T_1, T_2}^{\mathrm{pair}}$,
   $$\binom{n}{3} \le |L_{T_1}| \cdot D_3(T_1) + \binom{|H_{\mathrm{deep}}^{> T_1}|}{2} D_3(T_2) + h_{E_{\mathrm{ov}}}(3) + D_2(n).$$
   If $M \le n^{3/2 - \epsilon}$ ($0 < \epsilon < 1/2$), setting $T_1 = \lfloor \frac{1}{2} n^{1/2 + \epsilon/3} \rfloor$ and $T_2 = \lfloor \frac{1}{2} n^{2\epsilon/3} \rfloor$ gives $|L_{T_1}| D_3(T_1) + \binom{|H_{\mathrm{deep}}^{> T_1}|}{2} D_3(T_2) + D_2(n) \le \frac{1}{4}\binom{n}{3}$ for large $n$, so every remaining 3-overlap point $x \in \mathrm{Ov}_3(H_{\mathrm{deep}}^{> T_1}) \setminus U_{T_1, T_2}^{\mathrm{pair}}$ satisfies $\dim A_l > \frac{1}{2} n^{1/2 + \epsilon/3}$ for all $l \in T_{\mathrm{deep}}(x)$ and $\dim(A_{l_1} \cap A_{l_2}) > \frac{1}{2} n^{2\epsilon/3}$ for all $\{l_1, l_2\} \in \binom{T_{\mathrm{deep}}(x)}{2}$.

2. **(Sharpened RREF Layer Bounds on Remaining Intersections at $k = 3, 5$):** Every intersection flat $A_T$ ($T \subseteq H_{\mathrm{deep}}^{> T_1}$) of dimension $d_T = \dim A_T$ satisfies
   $$|A_T \cap \Lambda_3| \le \binom{s_0(A_T)}{3}\mathbf{1}_{0 \in A_T} + D_2(d_T) + \frac{s_{\max}(A_T)}{1 + \mathbf{1}_{0 \in A_T}}\binom{d_T}{2},$$
   $$|A_T \cap \Lambda_5| \le \binom{s_0(A_T)}{5}\mathbf{1}_{0 \in A_T} + D_4(d_T) + \frac{s_{\max}(A_T)}{1 + \mathbf{1}_{0 \in A_T}}\binom{d_T}{4}.$$

## Description

Proved in Theorem 5.2 of `attacks/round31-argon/21-column-class-meet-3way-k3.md`. Combines the two-scale pair-web slicing theorem [[S2565]] at $k = 3, 5$ with the sharpened RREF information-set layer bound [[S2702]].

## Evidence

- Proof: `attacks/round31-argon/21-column-class-meet-3way-k3.md` (§5, Theorem 5.2).

## History

- 2026-10-22: Created and proved by Agent 21 in Round 31 Wave 2.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R05.md`): Gap. Sealed S2565 is not the inequality cited (route 14 Thm 5.1 is); S0052 is not in `uses`; the $a_N$ inherited from S2244 is $M$-based and can sit below the S0052 threshold. Clause 2 is fine. |
- 2026-10-30 attacks/round35-repair/W2-C-report.md: Gap (R05); threshold now $\lceil\log_2\binom nk\rceil$, inequality carded as S3832, $k=3$ forcing S3833; clause 2 is S2702(2), last line.
