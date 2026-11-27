---
id: S2705
aliases: [S2705]
kind: theorem
status: refereed
priority: archived
title: "Three-way intersection weight-3 coverage bound and four-family splitting of Ov_3(H_deep) at k = 3"
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
author: round31-argon-21
uses: [S0001, S0047, S2240, S2343, S2560, S2567, S2700, S2702, S2704, S2400, S4060, S4080]
related: [S0351, S0622, S2149, S2346, S2708]
proofs: [attacks/round31-argon/21-column-class-meet-3way-k3.md]
tags: [Dicke, third-layer, high-deep-locus, three-way-intersection, multiplicity-coverage]
referees: [attacks/round35-repair/referee-R05.md]
statement_sha: 3ab201422d9c3473
---

## Statement

Let $\mathbf{1}_{\Lambda_3} = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l}$ on $\mathbb{F}_2^n$ ($n \ge 3$), fix $e_{\mathrm{sh}} = 0$ and $T_* = a_2 - 1 + 8 = O(\log n)$, and let $L = \{l \in [M] : \dim A_l \le T_*\}$, $U_{\le T_*} = \bigcup_{l \in L} A_l$, and $H_{\mathrm{deep}} = \{l \in [M] : \dim A_l > T_*,\ v_\varpi(c_l) \le -1\}$.

1. **(Unconditional Linear-in-$M$ Reduction with Low-3-Intersection Slicing):** For any threshold $T_3 \ge T_*$, let $\mathcal{T}_{\mathrm{lo}}(T_3) := \{T \in \binom{H_{\mathrm{deep}}}{3} : A_T \ne \emptyset,\ \dim A_T \le T_3\}$, let $\mathcal{F}_{\mathrm{lo}}^{\max}(T_3)$ be the inclusion-maximal flats in $\{A_T : T \in \mathcal{T}_{\mathrm{lo}}(T_3)\}$, and let $E_{\mathrm{hi}} \subseteq \mathbb{F}_2^n$ be any cover of $(\mathrm{Ov}_3(H_{\mathrm{deep}}) \setminus U_{\le T_*}) \setminus \bigcup_{T \in \mathcal{T}_{\mathrm{lo}}(T_3)} A_T$. Then unconditionally:
   $$\binom{n}{3} \le |L| \cdot D_3(T_*) + \big|\mathcal{F}_{\mathrm{lo}}^{\max}(T_3)\big| D_3(T_3) + h_{E_{\mathrm{hi}}}(3).$$

2. **(Exact Four-Family Multiplicity Coverage Bound on $\Lambda_3$):** For any integer $\mu \ge 3$ and any subset $Y_\mu \subseteq (\mathrm{Ov}_\mu(H_{\mathrm{deep}}) \setminus U_{\le T_*}) \cap \Lambda_3$ with $\binom{T_{\mathrm{deep}}(x)}{3} \subseteq \mathcal{T}$ for all $x \in Y_\mu$:
   $$\begin{aligned}
   \binom{\mu}{3} |Y_\mu| &\le \sum_{\substack{T \in \mathcal{T} \\ 0 \in A_T}} \Big[\binom{s_0(A_T)}{3} + s_0(A_T) P(A_T) + N_3^{\mathrm{odd}}(A_T)\Big] + \sum_{\substack{T \in \mathcal{T} \\ 0 \notin A_T}} \Big[\binom{s_0(A_T)}{2} s_b(A_T) + s_0(A_T) P_b(A_T) + |\mathcal{F}_{3,3}(A_T)|\Big] \\
   &\le \sum_{\substack{T \in \mathcal{T} \\ 0 \in A_T}} \left[\binom{s_0(A_T)}{3} + d_{\mathrm{red}}(A_T) + \binom{d_{\mathrm{red}}(A_T)}{2} + \frac{s_{\max}(A_T)}{2} s_0(A_T) d_{\mathrm{red}}(A_T) + \frac{s_{\max}(A_T)}{3}\binom{d_{\mathrm{red}}(A_T)}{2}\right] \\
   &\quad + \sum_{\substack{T \in \mathcal{T} \\ 0 \notin A_T}} \left[D_2(\dim A_T) + s_{\max}(A_T)\binom{\dim A_T}{2}\right].
   \end{aligned}$$

3. **(Valuation Hierarchy Filtering on Pure 3-Cells):** By [[S2344]](3) and [[S2401]], any triple $T = \{l_1, l_2, l_3\} \in \binom{H_{\mathrm{deep}}}{3}$ with a non-empty 3-cell $C_T^{\mathrm{deep}} \setminus U_{\le T_*} \ne \emptyset$ must have valuation profile $e_1 = e_2 > e_3 \ge 1$, while on the deepest shell $H_{\max}$, $\mathrm{Ov}_3(H_{\max}) \setminus U_{\le T_*} = \mathrm{Ov}_4(H_{\max}) \setminus U_{\le T_*}$.

## Description

Proved in Theorem 4.2 of `attacks/round31-argon/21-column-class-meet-3way-k3.md`. Combines the spanning-tree pair-web exchange [[S2343]] at $k = 3$ with the exact 4-family decomposition [[S2700]], the RREF reduced-flat bound [[S2702]], and the 3-way column-class meet law [[S2704]].

## Evidence

- Proof: `attacks/round31-argon/21-column-class-meet-3way-k3.md` (§4, Theorem 4.2).

## History

- 2026-10-22: Created and proved by Agent 21 in Round 31 Wave 2.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R05.md`): Minor. Clause 1 needs S2345(1), not sealed S2343 alone; $P \le \frac{s_{\max}}{2} d_{\mathrm{red}}$ is unproved in the route; the $H_{\max}$ equality needs S2344(1), not (2). Each repair is one line. |
- 2026-10-30 attacks/round35-repair/W3-A-report.md: clause 3 needs the profile, S2401(1), and the $H_{\max}$ equality, S2400(1) (R05). The sealed S2344(3) citation means the first sentence, which stands.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: clause 1 needs the closure off low flats and $E_{\mathrm{hi}}$ (R05); S4060 at $e=2$ with $E_{\mathrm{hi}}\subseteq\mathbb F_2^n$ does it.
- 2026-10-30 attacks/round36-referee/Z1-report.md: clause 3 uses the profile S2401(1), now S4080(1).
- 2026-10-30 $k=3$: clause 1 is S4060; route 21 never cites S0052; attacks/round36-referee/Y1-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
