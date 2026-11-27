---
id: S3368
aliases: [S3368]
kind: theorem
title: "Multi-cell same-cell disjoint-pair codimension-1 immunity and codimension-at-least-2 translation slicing"
status: refereed
priority: archived
created: 2026-10-26
date: 2026-10-26
round: attacks/round32-krypton
agent: 6
uses: [S2240, S2840, S3956]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149, S3103, S0001, S4151, S4156]
proofs: [attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md#thm-51]
referees: [attacks/round32-krypton/17-referee-coordinator-review.md, attacks/round36-referee/referee-N66.md]
tags: [Dicke, disjoint-pair-reflection, multi-cell, codimension-1-immunity, translation-slicing, round32]
statement_sha: 8eae61b041e29c45
---

## Statement

Let $F_E \subseteq \mathbb{F}_2^n$ be any affine flat of dimension $d_E := \dim F_E$, and suppose $x_1, x_2 \in (F_E \setminus U_{\le T_*}) \cap \Lambda_k$ is a disjoint-support pair ($\mathrm{supp}(x_1) \cap \mathrm{supp}(x_2) = \emptyset$) belonging to the **same** high cell ($T_H(x_1) = T_H(x_2) =: T_1$), with $u_{12} := x_1 + x_2 \in \mathrm{dir}(F_E) \cap \Lambda_{2k}$.
1. **(Universal Translation Invariance of All Codimension-$\le 1$ Subflats of $F_E$):** For **every** piece $l' \in [M]$ such that $A_{l'} \cap F_E \ne \emptyset$ and $\mathrm{codim}_{F_E}(A_{l'} \cap F_E) \le 1$,
   $$u_{12} \in \mathrm{dir}(A_{l'} \cap F_E) \qquad \text{and} \qquad u_{12} + (A_{l'} \cap F_E) = A_{l'} \cap F_E.$$
   Consequently, for every point $z \in F_E$ (regardless of which cell $z$ belongs to), $u_{12} + z \in A_{l'} \cap F_E \iff z \in A_{l'} \cap F_E$.
2. **(Multi-Cell Codimension-$\ge 2$ Translation Slicing Across Arbitrary Cells in $F_E$):** Let $E \subseteq (F_E \setminus U_{\le T_*}) \cap \Lambda_k$ be any multi-cell subset containing $(x_1, x_2)$, with $E^{\mathrm{core}}(x_1, x_2) := \{x \in E : \mathrm{supp}(x) \subseteq \mathrm{supp}(x_1) \sqcup \mathrm{supp}(x_2)\}$ ($|E^{\mathrm{core}}(x_1, x_2)| \le \binom{2k}{k}$). For every $x_3 \in E \setminus E^{\mathrm{core}}(x_1, x_2)$ (in **any** cell $T_H(x_3)$ inside $F_E$), unless $u_{12} + x_3 \in (\Omega_{T_H(x_3)}^\circ \cap F_E) \setminus \Lambda_k$, the point $x_3$ is covered by subflats of $F_E$ of codimension at least $2$ (dimension $\le d_E - 2$):
   $$E \setminus E^{\mathrm{core}}(x_1, x_2) \subseteq \bigcup_{x_3 \in E} \Big(u_{12} + \big((\Omega_{T_H(x_3)}^\circ \cap F_E) \setminus \Lambda_k\big)\Big) \ \cup \ \bigcup_{\substack{l \in [M] \\ \mathrm{codim}_{F_E}(A_l \cap F_E) \ge 2}} \Big[\big(A_l \cap F_E\big) \cup \big(u_{12} + (A_l \cap F_E)\big)\Big].$$
   Furthermore, if $E$ contains two mutually disjoint same-cell pairs $(x_1, x_2)$ and $(x_3, x_4)$ with $(\mathrm{supp}(x_1) \sqcup \mathrm{supp}(x_2)) \cap (\mathrm{supp}(x_3) \sqcup \mathrm{supp}(x_4)) = \emptyset$, then $E^{\mathrm{core}}(x_1, x_2) \cap E^{\mathrm{core}}(x_3, x_4) = \emptyset$, eliminating the $\binom{2k}{k}$ remainder completely.

## Description

Extends codimension-1 puncture immunity (`S2842(1)`) and disjoint-pair translation reflection (`S2844`, `S3123`) from a single punctured cell $\Omega_T^\circ$ to an arbitrary multi-cell subset $E \subseteq (F_E \setminus U_{\le T_*}) \cap \Lambda_k$. Whenever $x_1, x_2 \in E$ is a disjoint pair in the same cell ($T_H(x_1) = T_H(x_2)$), $x_1$ and $x_2$ lie on the same side of every codimension-1 hyperplane $A_{l'} \cap F_E$ ($l' \in [M]$), so $u_{12} = x_1 + x_2 \in \mathrm{dir}(A_{l'} \cap F_E)$ leaves every codimension-$\le 1$ flat intersection invariant across all cells in $F_E$.

## Evidence

Proved in `attacks/round32-krypton/06-sunflower-w-pullback-and-erdos-rado-on-ov4.md` Section 5 (Theorem 5.1) and exhaustively verified across all 510 same-side hyperplanes on $\mathbb{F}_2^9$ in `scripts/r32_06_sunflower_ov4_w_pullback_check.py`.

## History

- 2026-10-26: Created in Round 32 (branch `krypton`) by Agent 06.
- 2026-10-29 refereed Correct by an independent read-only referee pass of the round-32 review (`attacks/round32-krypton/17-referee-coordinator-review.md`, section 3, Route 06, Agent 06); every step checked. Remark: same-side functional argument; script exhausts $k=3$, $n=9$
- 2026-10-30 attacks/round35-repair/W2-I-report.md: only core disjointness is cited, so S3123 goes to S3956.
- 2026-10-30 attacks/round35-repair/W3-A-report.md: route 06 Theorem 5.1 never cites S2622; the proof is a same-side functional argument with S2840(3).
- 2026-10-30 attacks/round36-referee/Z1-report.md: round 32 route 06 never names it; same-side functional argument.
- 2026-10-30 Route 06 Thm 5.1 proof is a same-side functional with S2840(3); S2842 and S2844 appear only in its preamble; attacks/round36-referee/Z8-report.md.
- 2026-10-31 round 36 referee (`attacks/round36-referee/referee-N66.md`): Minor. (1) is proved. Route's proof of (2) assumes $\Omega^\circ \setminus \Lambda_k = \emptyset$; the sealed display does not, and one extra case gives it. Disjoint cores need $k \ge 1$, implicit via S2840. |
- 2026-10-31 Per attacks/round36-referee/referee-N66.md, S2241 is never invoked; S2240, S2840 and S3956 are what is needed.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
