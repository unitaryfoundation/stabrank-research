---
id: S3123
aliases: [S3123]
kind: theorem
title: "Two-pair remainder-free translation reflection slicing and matching-depth layer-drop dichotomy on deep cells"
status: deprecated
priority: high
created: 2026-10-22
date: 2026-10-22
round: attacks/round31-argon
agent: 42
uses: [S0001, S2140, S2240, S2241, S2402, S2420, S2622, S2840, S2842, S2844]
assumes: []
concludes: []
related: [S0023, S0045, S0351, S0622, S2149]
proofs: [attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md#thm-41]
referees: []
tags: [dicke, disjoint-pair-reflection, matching-number, remainder-free-slicing, deep-cell, round31]
superseded_by: S3956
statement_sha: 576363eba21c3ea5
---

## Statement

Let $E_T := \Omega_T^\circ \cap \Lambda_k$ ($\Omega_T^\circ = C_T^{\mathrm{deep}} \setminus U_{\le T_*}$ or $C_T^H \setminus U_{\le T_*}$), let $F_T^{(k)} := \mathrm{aff}_{\mathbb{F}_2}(E_T) \subseteq A_T^{(k)}$ have dimension $d_T^{(k)} := \dim F_T^{(k)}$, and let $\nu(E_T)$ be the maximum number of pairwise disjoint sets in $\{\mathrm{supp}(x) : x \in E_T\}$.
1. **(Low Matching Number $\nu(E_T) \le \nu_0 \implies O_k(D_{k-1}(d_T^{(k)}))$ Layer-Drop Bound):** If $\nu(E_T) \le \nu_0$ ($\nu_0 \ge 1$, in particular $\nu_0 = 3$), the union $U_{\mathrm{hit}}$ of a maximal matching in $E_T$ has size $\le k\nu_0$ and meets $\mathrm{supp}(x)$ for every $x \in E_T$, covering $100\%$ of $E_T$ by at most $k\nu_0$ coordinate-pinned subflats of layer $k - 1$:
   $$h_{E_T}(k) \le k \nu(E_T) \cdot D_{k-1}\!\big(d_T^{(k)}\big) \le k \nu_0 \cdot D_{k-1}\!\big(d_T^{(k)}\big), \qquad |E_T| \le k \nu_0 \cdot D_{k-1}\!\big(d_T^{(k)}\big).$$
2. **(Four-Matching $\nu(E_T) \ge 4 \implies$ Remainder-Free Two-Translation Bijection Into Codimension-$\ge 2$ Punctures):** If $\nu(E_T) \ge 4$, pick four vectors $x_1, x_2, x_3, x_4 \in E_T$ with pairwise disjoint supports $X_s = \mathrm{supp}(x_s)$ ($1 \le s \le 4$) and set $u_{12} := x_1 + x_2$, $u_{34} := x_3 + x_4 \in \mathrm{dir}(F_T^{(k)}) \cap \Lambda_{2k}$. Because $(X_1 \sqcup X_2) \cap (X_3 \sqcup X_4) = \emptyset$, the two exceptional cores $E_T^{\mathrm{core}}(x_1, x_2)$ and $E_T^{\mathrm{core}}(x_3, x_4)$ of `S2844(1)` are completely disjoint ($E_T^{\mathrm{core}}(x_1, x_2) \cap E_T^{\mathrm{core}}(x_3, x_4) = \emptyset$), yielding an exact **remainder-free covering of $100\%$ of $E_T$**:
   $$E_T \subseteq \bigcup_{u \in \{u_{12}, u_{34}\}} \Bigg[\Big(u + \big((\Omega_T^\circ \cap F_T^{(k)}) \setminus \Lambda_k\big)\Big) \cup \bigcup_{l' \in L \cup (H \setminus T)} \Big(u + (A_{l'} \cap F_T^{(k)})\Big)\Bigg],$$
   where every non-empty puncture $A_{l'} \cap F_T^{(k)}$ ($l' \in L \cup (H \setminus T)$) has codimension $\ge 2$ in $F_T^{(k)}$ ($\dim(A_{l'} \cap F_T^{(k)}) \le \min(\dim A_{l'}, d_T^{(k)} - 2)$).
3. **(Pure Codimension-$\ge 2$ Slicing of Outside-Layer Void Cells):** Whenever $\Omega_T^\circ \setminus \Lambda_k = \emptyset$ (`S2240`, `S2241(2)`, `S2402`, `S2622(2)`), either $\nu(E_T) \le 3$ and $h_{E_T}(k) \le 3k \cdot D_{k-1}(d_T^{(k)})$, or $\nu(E_T) \ge 4$ and
   $$h_{E_T}(k) \le 2 |L(F_T^{(k)})| \cdot D_k(T_*) + 2 \sum_{\substack{l' \in H \setminus T \\ A_{l'} \cap F_T^{(k)} \ne \emptyset}} D_k\!\Big(\min\big(\dim A_{l'},\; d_T^{(k)} - 2\big)\Big).$$

## Description

Strengthens `S2844` by showing that whenever $E_T = \Omega_T^\circ \cap \Lambda_k$ has matching number $\nu(E_T) \ge 4$ (two mutually disjoint pairs $(x_1, x_2)$ and $(x_3, x_4)$), the two exceptional cores $E_T^{\mathrm{core}}(x_1, x_2)$ and $E_T^{\mathrm{core}}(x_3, x_4)$ of size $\le \binom{2k}{k}$ have empty intersection, so $100\%$ of $E_T$ (with zero $\binom{2k}{k}$ remainder) is covered by the two outside-layer translations $u_{12} + (F_T^{(k)} \setminus \Lambda_k)$ and $u_{34} + (F_T^{(k)} \setminus \Lambda_k)$, while if $\nu(E_T) \le 3$, $E_T$ has a vertex cover of size $\le 3k$ and satisfies $h_{E_T}(k) \le 3k \cdot D_{k-1}(d_T^{(k)})$.

## Evidence

Proved in `attacks/round31-argon/42-sunflower-disjoint-pair-cell-collapse.md` Section 4 (Theorem 4.1).

## History

- 2026-10-22: Created in Round 31 Wave 3 (branch `argon`) by Agent 42.
- 2026-10-30 round 35 referee (`attacks/round35-repair/referee-R16.md`): Overclaimed. (1), (3) and the covering in (2) correct. Codimension $\ge2$ for $l'\in H\setminus T$ fails for shallow $l'$ on the deep branch (Ex A, codimension 0); S2844 has $H_{\mathrm{deep}}\setminus T$. |
- 2026-10-30 attacks/round35-repair/W2-I-report.md: index set of (2) corrected to that of S2844, and (1) stated for any subset of the layer; successors S3955, S3956.
