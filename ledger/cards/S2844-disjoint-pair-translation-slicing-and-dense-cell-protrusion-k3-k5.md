---
id: S2844
aliases: [S2844]
kind: theorem
title: "Disjoint-Pair Translation Reflection Slicing and Outside-Layer Forcing on Deep Cells at k = 3 and k = 5"
status: refuted
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
agent: 28
uses: [S2240, S2241, S2402, S2420, S2422, S2840, S2841, S2842]
assumes: []
concludes: []
related: [S0351, S0622, S2149, S4151]
proofs: [attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md#thm-51, attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
referees: [attacks/round31-argon/47-referee-round31-wave1-wave2-key-chains.md]
tags: [dicke, disjoint-pair-reflection, deep-cell-slicing, outside-layer-forcing, third-layer, fifth-layer, round31]
superseded_by: S4151
statement_sha: 5b6ce4748e393d97
---

## Statement

Let $t = \sum_{l=1}^M c_l \tau_l \mathbf{1}_{A_l} = \mathbf{1}_{\Lambda_k}$ ($k \ge 1$ fixed, in particular $k = 3$ or $k = 5$), fix $T_* \ge k$ and $e_{\mathrm{sh}} \ge 0$, and let $\Omega_T := C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ (or $C_T^H \setminus U_{\le T_*}$ at $e_{\mathrm{sh}} = 0$) be the punctured cell of a non-empty subset $T \subseteq H_{\mathrm{deep}}$. Set $E_T := \Omega_T \cap \Lambda_k$ and let $F_T^{(k)} := \operatorname{aff}_{\mathbb{F}_2}(E_T) \subseteq A_T^{(k)}$ have dimension $d_T^{(k)} := \dim F_T^{(k)} \le \dim A_T$.
1. **(Intersecting vs. Disjoint-Pair Dichotomy on $E_T$):** Either:
   - **Case 1 (Intersecting Family — No Disjoint Pair in $E_T$):** Every pair $x_1, x_2 \in E_T$ has $\operatorname{supp}(x_1) \cap \operatorname{supp}(x_2) \ne \emptyset$. Then fixing any $x_1 \in E_T$ covers $E_T$ by the $k$ coordinate-pinned subflats $F_{T,i}^{(k)} := \{x \in F_T^{(k)} : x_i = 1\}$ ($i \in \operatorname{supp}(x_1)$), yielding
     $$h_{E_T}(k) \le k \cdot D_{k-1}\!\big(d_T^{(k)}\big), \qquad |E_T| \le k \cdot D_{k-1}\!\big(d_T^{(k)}\big).$$
   - **Case 2 (Disjoint Pair Exists — Bijective Translation Reflection into Codimension-$\ge 2$ Punctures):** There exist $x_1, x_2 \in E_T$ with $\operatorname{supp}(x_1) \cap \operatorname{supp}(x_2) = \emptyset$. Let $u_{12} := x_1 + x_2 \in \operatorname{dir}(F_T^{(k)}) \cap \Lambda_{2k}$ and $E_T^{\mathrm{core}}(x_1, x_2) := \{x_3 \in E_T : \operatorname{supp}(x_3) \subseteq \operatorname{supp}(x_1) \sqcup \operatorname{supp}(x_2)\}$ ($|E_T^{\mathrm{core}}(x_1, x_2)| \le \binom{2k}{k}$). Then for every $x_3 \in E_T \setminus E_T^{\mathrm{core}}(x_1, x_2)$, $y(x_3) = u_{12} + x_3 \in F_T^{(k)} \cap (\Lambda_{k+2} \cup \dots \cup \Lambda_{3k}) \subseteq F_T^{(k)} \setminus \Lambda_k$, and reflecting by $u_{12}$ yields
     $$E_T \setminus E_T^{\mathrm{core}}(x_1, x_2) \subseteq \Big(u_{12} + \big((\Omega_T \cap F_T^{(k)}) \setminus \Lambda_k\big)\Big) \cup \bigcup_{l' \in L} \Big(u_{12} + (A_{l'} \cap F_T^{(k)})\Big) \cup \bigcup_{l' \in H_{\mathrm{deep}} \setminus T} \Big(u_{12} + (A_{T \cup \{l'\}} \cap F_T^{(k)})\Big),$$
     where every non-empty puncture $A_{l'} \cap F_T^{(k)}$ ($l' \in L \cup (H_{\mathrm{deep}} \setminus T)$) has codimension $\ge 2$ in $F_T^{(k)}$ ($\dim(A_{l'} \cap F_T^{(k)}) \le \min(\dim A_{l'}, d_T^{(k)} - 2)$).
2. **(Outside-Layer Void Cells Force Pure Codimension-$\ge 2$ External Slicing):** Whenever $\Omega_T \setminus \Lambda_k = \emptyset$ (which holds for all 1-cells by `S2240`, all full-web 2-cells with $\max(e_1, e_2) \ge 3$ by `S2241(2)`, all co-locked full-web 3-cells with $e_3 \ge 3$ or $\delta \ge 3$ by `S2402(2)-(3)`, and all flat-closed cells with $\dim A_T > d_{\mathrm{cut}}(|T|)$ by `S2422(2)`), the term $u_{12} + ((\Omega_T \cap F_T^{(k)}) \setminus \Lambda_k)$ is empty, so $E_T \setminus E_T^{\mathrm{core}}(x_1, x_2)$ is covered entirely by the translated codimension-$\ge 2$ external flats $u_{12} + (A_{l'} \cap F_T^{(k)})$, and the 3-sunflower protrusion set $Y_{\mathrm{sf}}(E_T) \subseteq F_T^{(k)} \setminus \Lambda_k$ satisfies
   $$\sum_{l' \in L} \big|A_{l'} \cap Y_{\mathrm{sf}}(E_T)\big| + \sum_{l' \in H_{\mathrm{deep}} \setminus T} \big|A_{T \cup \{l'\}} \cap Y_{\mathrm{sf}}(E_T)\big| \ge \big|Y_{\mathrm{sf}}(E_T)\big| \ge \frac{\binom{|E_T|}{3}}{M_{\mathrm{sf}}(k)\binom{f(k, 3) + 1}{3}}.$$

## Description

Combines the disjoint-pair translation bijection (`S2840`), the cubic 3-sunflower outside-layer protrusion bound (`S2841`), and codimension-1 puncture immunity (`S2842`) on any deep cell $E_T = (\Omega_T \cap \Lambda_k)$. Either $E_T$ is an intersecting family bounded by $k \cdot D_{k-1}(d_T^{(k)})$, or a single disjoint pair $x_1, x_2 \in E_T$ reflects $E_T \setminus E_T^{\mathrm{core}}(x_1, x_2)$ by $u_{12} = x_1 + x_2$ into outside-layer points of $F_T^{(k)}$ that must either lie in $\Omega_T \setminus \Lambda_k$ or be covered by external flats of codimension at least $2$ in $F_T^{(k)}$.

## Evidence

Proved in `attacks/round31-argon/28-affine-plane-3point-protrusion-k3-k5.md` Section 5 (Theorem 5.1).

Refuted in round 36: the counterexample is in `attacks/round36-referee/referee-N12.md`, under this card.

## History

- 2026-10-22: Created in Round 31 Wave 2 (branch `argon`) by Agent 28.
- 2026-10-30 attacks/round35-repair/W2-B-report.md: codimension law comes from S2842(2), already in uses.
- 2026-10-30 attacks/round35-repair/W3-D-report.md: route 28 names S2346 in its preamble only; the card has no slicing inequality.
- 2026-10-30 round 36 referee (`attacks/round36-referee/referee-N12.md`): Wrong. Clause 2 drops $|E_T|\ge f(k,3)+1$: explicit $k=3$, $n=6$ cell has $|E_T|=4$, $Y_{\mathrm{sf}}=\emptyset$, positive right side. Also S2422(2) is cited backwards. |
- 2026-10-30 Clause 2 drops $|E_T|\ge f(k,3)+1$, $k=3$, $n=6$ (attacks/round36-referee/referee-N12.md), and cites S2422(2) backwards; the rest stands in S4151; attacks/round36-referee/Z8-report.md.
