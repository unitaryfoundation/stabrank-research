---
id: S2704
aliases: [S2704]
kind: lemma
status: refereed
priority: archived
title: "Three-way intersection swap-graph, lower-shell, and column-class meet law on A_123"
date: 2026-10-22
created: 2026-10-22
round: attacks/round31-argon
author: round31-argon-21
uses: [S0001, S1640, S2560, S2700, S2701, S2702, S2703, S4100]
related: [S0351, S2149, S2567, S2705, S2708]
proofs: [attacks/round31-argon/21-column-class-meet-3way-k3.md]
tags: [Dicke, third-layer, three-way-intersection, column-classes, swap-graph, biclique]
referees: [attacks/round35-repair/referee-R05.md]
statement_sha: c8b2a3a18927c2c8
---

## Statement

Let $A_{l_1}, A_{l_2}, A_{l_3} \subseteq \mathbb{F}_2^n$ be affine flats with non-empty 3-way intersection $A_{123} := A_{l_1} \cap A_{l_2} \cap A_{l_3}$ of dimension $d_{123} := \dim A_{123}$. For any flat $A$, let $E_{\mathrm{swap}}(A) := \{\{i, j\} \in \binom{[n]}{2} : e_i + e_j \in \mathrm{dir}(A)\} = \binom{C_0(A)}{2} \sqcup \bigsqcup_{v \in \mathcal{V}_{\mathrm{nz}}(A)} \binom{C_v(A)}{2}$ be its swap-pair cluster graph and $G_2(A) := ([n], A \cap \Lambda_2)$ its weight-2 section graph (`S2540`).

1. **(Exact Graph and Lower-Shell Meet Laws):**
   $$C_0(A_{123}) = C_0(A_{l_1}) \cap C_0(A_{l_2}) \cap C_0(A_{l_3}), \qquad E_{\mathrm{swap}}(A_{123}) = E_{\mathrm{swap}}(A_{l_1}) \cap E_{\mathrm{swap}}(A_{l_2}) \cap E_{\mathrm{swap}}(A_{l_3}),$$
   $$A_{123} \cap \Lambda_1 = \bigcap_{r=1}^3 (A_{l_r} \cap \Lambda_1), \qquad G_2(A_{123}) = G_2(A_{l_1}) \cap G_2(A_{l_2}) \cap G_2(A_{l_3}),$$
   and the non-free swap pairs of $A_{123}$ satisfy
   $$\bigsqcup_{w \in \mathcal{V}_{\mathrm{nz}}(A_{123})} \binom{C_w(A_{123})}{2} = \left(\bigcap_{r=1}^3 E_{\mathrm{swap}}(A_{l_r})\right) \setminus \binom{\bigcap_{r=1}^3 C_0(A_{l_r})}{2}.$$

2. **(Origin-Containing vs. Origin-Avoiding Dichotomy on $A_{123} \cap \Lambda_3$):**
   - If $0 \in A_{l_1}, 0 \in A_{l_2}, 0 \in A_{l_3}$ ($0 \in A_{123}$), then $\mathcal{F}_{3,1}(A_{123}) = \emptyset$ and
     $$|A_{123} \cap \Lambda_3| = \binom{s_0(A_{123})}{3} + s_0(A_{123}) P(A_{123}) + N_3^{\mathrm{odd}}(A_{123}),$$
     where $N_3^{\mathrm{odd}}(A_{123}) \le \min\!\big(\frac{s_{\max}(A_{123})}{3}\binom{n - s_0(A_{123})}{2},\, d_{\mathrm{red}}(A_{123}) + (1 + \frac{s_{\max}(A_{123})}{3})\binom{d_{\mathrm{red}}(A_{123})}{2},\, s_{\max}(A_{123})^3 \binom{d_{\mathrm{code}}(A_{123}) + 1}{2}\big)$.
   - If $0 \notin A_{l_r}$ for at least one $r \in \{1, 2, 3\}$ ($0 \notin A_{123}$), then $\mathcal{F}_{3,0}(A_{123}) = \emptyset$, $s_b(A_{123}) = |\bigcap_{r=1}^3 (A_{l_r} \cap \Lambda_1)| \le \min_{r: 0 \notin A_{l_r}} s_{b_r}(A_{l_r}) \le \min_{r: 0 \notin A_{l_r}} s_{\max}(A_{l_r})$, and
     $$|A_{123} \cap \Lambda_3| \le \binom{s_0(A_{123})}{2} s_b(A_{123}) + s_0(A_{123}) P_b(A_{123}) + D_2\big(d_{\mathrm{red}}(A_{123})\big) + \frac{s_{\max}(A_{123})}{3}\binom{d_{\mathrm{red}}(A_{123})}{2} \le D_2(d_{123}) + s_{\max}(A_{123})\binom{d_{123}}{2}.$$

## Description

Proved in Lemma 4.1 of `attacks/round31-argon/21-column-class-meet-3way-k3.md`. Combines the column-class meet law [[S2560]](2) and the weight-2 graph classification [[S2540]] with the exact weight-3 structure theorem [[S2700]] and the RREF reduced-flat bounds [[S2702]]–[[S2703]] on $A_{123} = A_{l_1} \cap A_{l_2} \cap A_{l_3}$.

## Evidence

- Proof: `attacks/round31-argon/21-column-class-meet-3way-k3.md` (§4, Lemma 4.1).
- Computational verification: `scripts/r31_21_verify.py` (`S2709`).

## History

- 2026-10-22: Created and proved by Agent 21 in Round 31 Wave 2.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R05.md`): Minor. Meet laws and dichotomy hold. The first term of the min for $N_3^{\mathrm{odd}}$ is not in the three results the route cites; S2561(2) at $r = 3$ gives it. |
- 2026-10-30 Takes the graph $G_2(A)$ and its classification from S4100; the tail is not used. See attacks/round36-referee/Z3-report.md.
- 2026-11-27 archived (ledger cleanup): a true result outside the dependency cone of every live card, with no bearing on $T$ powers or approximate rank as carded; the open goals are [[S41800]] and [[S41810]]. Cite it freely; set the priority back if a live card comes to use it. Priority was high.
